// No DOM or renderer dependencies. Search records have the catalog.json shape.
const ReferenceSearch = (() => {
  const norm = s => s.normalize("NFKC").toLowerCase().replace(/[-_\s]+/gu, " ").trim();
  const idOf = s => norm(s.replace(/^mcfx:/i, "")).replaceAll(" ", "_");

  function create(entries, { groups, phrases, search: config }) {
    const aliases = new Map(), byId = new Map();
    const add = (term, field, key) => {
      const word = norm(term), tag = field + ":" + key;
      if (!aliases.has(word)) aliases.set(word, new Set());
      aliases.get(word).add(tag);
    };
    for (const [field, terms] of Object.entries(groups)) {
      for (const [key, term] of Object.entries(terms)) {
        for (const word of [key, ...Object.values(term.label), ...term.aliases.en, ...term.aliases.ko]) add(word, field, key);
      }
    }
    const natural = new Set(aliases.keys());
    const words = new Map();
    for (const [word, tags] of aliases) for (const tag of tags) {
      if (!words.has(tag)) words.set(tag, []);
      words.get(tag).push(word);
    }
    const phrasesToKeep = new Set([...natural, ...config.literalPhrases]);
    for (const [field, values] of Object.entries(config.extras)) for (const key of values) add(key, field, key);
    const compounds = new Map(Object.entries(phrases).map(([k, v]) => [norm(k), v]));
    const maxWords = Math.max(...[...phrasesToKeep, ...compounds.keys()].map(k => k.split(" ").length));

    for (const e of entries) {
      const m = e.metadata, tech = e.technical, fields = {};
      for (const field of Object.keys(groups)) fields[field] = m?.[field] || [];
      fields.style = e.style;
      fields.technique = tech.features;
      fields.script = [tech.script, ...(tech.script === "required" ? [] : ["usable"])];
      const status = e.review.bedrock.status;
      fields.tested = [status === "passed" ? "bedrock" : status];
      const tags = new Set(Object.entries(fields).flatMap(([f, keys]) => keys.map(k => f + ":" + k)));
      const names = [e.id, ...Object.values(m?.name || {})].map(norm);
      const keywords = [...Object.values(m?.keywords || {}).flat(), ...e.style, config.drivers[tech.driver] || "",
        tech.driver ? "script api" : "", ...tech.features].map(norm);
      const text = [e.summary, ...Object.values(m?.description || {})].map(norm);
      const tokens = new Set([...names,...keywords,...text].join(" ").match(/[a-z0-9가-힣]+/g));
      byId.set(e.id, { e, tags, fields, names, keywords, text, tokens });
    }

    function parse(query) {
      const hard = [], soft = [];
      let similar = "", mode = "balanced", literal = [];
      const tokens = query.normalize("NFKC").trim().match(/-?(?:[a-z]+:)?"[^"]*"|\S+/gi) || [];
      for (let i = 0; i < tokens.length; i++) {
        let raw = tokens[i], negative = raw.startsWith("-");
        if (negative) raw = raw.slice(1);
        const match = raw.match(/^([a-z]+):(.+)$/i);
        if (match) {
          const field = match[1].toLowerCase(), value = match[2].replaceAll('"', "");
          if (field === "similar") similar = idOf(value);
          else if (field === "by" && (value === "balanced" || Object.hasOwn(config.similarityModes || {}, value))) mode = value;
          else if (field === "mcfx") hard.push({ id: idOf(value), negative });
          else {
            const any = value.split("|").flatMap(v => [...(aliases.get(norm(v)) || [])].filter(t => t.startsWith(field + ":")));
            hard.push({ any, negative });
          }
          continue;
        }
        if (negative || raw.startsWith('"')) {
          hard.push({ phrase: norm(raw.replaceAll('"', "")), negative });
          continue;
        }
        let word = norm(raw);
        for (let n = Math.min(maxWords, tokens.length - i); n > 1; n--) {
          const part = tokens.slice(i, i+n);
          if (part.some(t => /^-|[:"]/.test(t))) continue;
          const candidate = norm(part.join(" "));
          if (phrasesToKeep.has(candidate) || compounds.has(candidate)) { word = candidate; i += n-1; break; }
        }
        if (!word || (tokens.length > 1 && config.skip.includes(word))) continue;
        literal.push(word);
        if (Object.hasOwn(config.synonyms || {}, word)) word = config.synonyms[word];
        const stem = word.replace(/(에서|으로|을|를|의|이|가|에|로|와|과)$/u, "");
        const key = natural.has(word) || compounds.has(word) ? word : stem;
        if (compounds.has(key)) {
          for (const tag of compounds.get(key)) soft.push({ word, any: [tag] });
        } else soft.push({ word, any: natural.has(key) ? [...aliases.get(key)] : [] });
      }
      return { hard, soft, similar, mode, literal: literal.join(" ") };
    }

    function similarity(a, b, mode) {
      const weights = config.similarityModes?.[mode] || config.similarity;
      const required = mode === "balanced" ? Object.keys(weights).filter(k => k !== "technique")
        : mode === "appearance" ? ["shape", "element", "color"] : [mode];
      if (!required.some(f => a.fields[f].some(k => b.fields[f].includes(k)))) return 0;
      let total = 0;
      for (const [field, weight] of Object.entries(weights)) {
        const left = a.fields[field], right = b.fields[field];
        const common = left.filter(k => right.includes(k)).length;
        if (common) total += Math.round(100 * weight * common / (left.length + right.length - common));
      }
      return total;
    }

    function search(query, newest = false) {
      const { hard, soft, similar, mode, literal } = parse(query);
      const source = byId.get(similar), results = [];
      if (similar && !source) return [];
      for (const row of byId.values()) {
        const { e, tags, names, keywords, text } = row;
        if (row === source) continue;
        const contains = word => names.some(s => s.includes(word)) ? 100 :
          keywords.some(s => s.includes(word)) ? 20 : text.some(s => s.includes(word)) ? 10 : 0;
        const matched = [], missing = [];
        let score = source ? similarity(source, row, mode) : 0;
        if (source && !score) continue;
        if (hard.some(h => {
          const hit = h.any ? h.any.find(t => tags.has(t)) : h.id !== undefined ? e.id === h.id && e.identifier : contains(h.phrase) && h.phrase;
          if (hit && !h.negative) { matched.push(hit); if (h.id) score += 1000; }
          return Boolean(hit) === h.negative;
        })) continue;
        const exact = literal && names.includes(literal);
        if (exact) score += literal === names[0] ? 1000 : 500;
        let hits = 0;
        for (const { word, any } of soft) {
          const found = any.filter(t => tags.has(t));
          const aliasScore = w => {
            // Do not match heal inside health, or single Korean syllables inside unrelated words.
            if ((w.length === 1 || /^[a-z0-9]+$/.test(w)) && !row.tokens.has(w)) return 0;
            return Math.min(contains(w), 20);
          };
          const lexical = any.length ? Math.max(...any.flatMap(t => words.get(t).map(aliasScore))) : contains(word);
          const points = Math.max(lexical, ...found.map(t => config.weights[t.split(":")[0]]));
          if (points) { score += points; hits++; matched.push(...(found.length ? found : [word])); }
          else missing.push(any.length === 1 ? any[0] : word);
        }
        if (hits * 2 < soft.length) continue;
        results.push({ id: e.id, score, matched, missing, partial: !!missing.length, added: e.added });
      }
      return results.sort((a, b) => Number(a.partial) - Number(b.partial) ||
        (newest ? (a.added ?? Infinity) - (b.added ?? Infinity) : 0) ||
        b.score - a.score || (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
    }
    return { search, parse, byId };
  }
  return { create };
})();
if (typeof module !== "undefined") module.exports = ReferenceSearch;
