// Public shelf only. Draft and batch previews retain their supplied order and data.
function browseReferences(items, terms, { copy, follow, open, title }) {
  const $ = id => document.getElementById(id);
  const original = items.slice(), lookup = new Map(items.map(e => [e.name, e]));
  const index = ReferenceSearch.create(items.map(e => ({
    particle_license: e.particle_license, id: e.name, identifier: e.particle.particle_effect.description.identifier, summary: e.about,
    style: e.tags, metadata: e.metadata || null, technical: e.technical, review: e.review, added: e.added ?? null,
  })), terms);
  const panels = {
    purpose: "Purpose", placement: "Placement", color: "Color",
    shape: "Shape", motion: "Motion", element: "Element",
    technique: "Technique", script: "Script API", tested: "Bedrock",
  };
  const extras = {
    usable: "Works without scripts", required: "Required",
    optional: "Optional", none: "None", bedrock: "Verified",
    partial: "Partial", unknown: "Unverified", failed: "Known differences",
  };
  const fields = Object.keys(panels);
  const sections = new Map([...$("shelf").children].map(s => [s.dataset.group, s]));
  const partial = document.createElement("section");
  partial.append(document.createElement("h2"), document.createElement("div"));
  partial.lastChild.className = "grid";
  partial.id = "partial";
  $("shelf").append(partial);
  const canSort = items.some(e => e.added != null);
  let selected, category, similar, query, newest, restored, typing = false;
  const label = (field, key) => terms.groups[field]?.[key]?.label.en || (extras[key] ? extras[key] : key);
  const keys = f => terms.search.extras[f] || Object.keys(terms.groups[f]);
  const button = (text, click) => {
    const b = document.createElement("button");
    b.type = "button";
    b.textContent = text;
    b.onclick = click;
    return b;
  };
  function navigate(update, replace = false) {
    const url = new URL(location.href);
    url.hash = "";
    update(url.searchParams);
    if (url.href === location.href) return;
    history[replace ? "replaceState" : "pushState"](null, "", url);
    restore();
    if ($("sheet").open) follow();
    const bar = document.querySelector(".bar");
    if (bar.getBoundingClientRect().top <= 0) window.scrollTo(0, $("shelf").offsetTop - bar.offsetHeight);
  }
  function clear(params) {
    for (const key of ["q", "category", "sort", "similar", "by", ...fields]) params.delete(key);
  }
  function jump(field, key) {
    navigate(params => { clear(params); params.set(field === "style" ? "category" : field, key); });
  }
  function toggle(field, key) {
    navigate(params => {
      const set = new Set(selected[field]);
      if (!set.delete(key)) set.add(key);
      if (set.size) params.set(field, [...set].join("|"));
      else params.delete(field);
    });
  }
  function makeFilters() {
    const compact = matchMedia("(max-width: 620px)");
    const placeholder = () => {
      $("search").placeholder = compact.matches ? "Search" : "Search effects, styles or mcfx: IDs";
    };
    compact.addEventListener("change", placeholder);
    placeholder();
    $("none").textContent = "No matches. Try fewer filters.";
    for (const field of fields) {
      const details = document.createElement("details"), summary = document.createElement("summary");
      summary.textContent = panels[field];
      details.append(summary);
      details.dataset.field = field;
      for (const k of keys(field)) {
        const b = button(label(field,k), () => toggle(field, k));
        b.dataset.key = k;
        b.append(document.createElement("span"));
        details.append(b);
      }
      $("facets").append(details);
    }
  }
  function restore() {
    if (restored === location.search) return;
    restored = location.search;
    const params = new URLSearchParams(location.search);
    category = Object.hasOwn(terms.groups.style, params.get("category")) ? params.get("category") : "all";
    similar = lookup.has(params.get("similar")) ? params.get("similar") : "";
    newest = canSort && params.get("sort") === "newest";
    query = params.get("q") || "";
    if ($("search").value !== query) $("search").value = query;
    selected = Object.fromEntries(fields.map(f => [f, new Set(params.getAll(f).flatMap(v => v.split("|")).filter(k => keys(f).includes(k)))]));
    const active = fields.filter(f => selected[f].size);
    const modes = { balanced:"Balanced", appearance:"Appearance", motion:"Motion", technique:"Technique", purpose:"Purpose" };
    const by = Object.hasOwn(modes, params.get("by")) ? params.get("by") : "balanced";
    const ranked = !!(query.trim() || similar);
    const hits = ranked || newest || active.length || category !== "all" ? index.search([query, similar && "similar:" + similar + " by:" + by].filter(Boolean).join(" "), newest)
      : original.map(e => ({ id:e.name }));
    const counts = new Map(), full = [], near = [];
    for (const e of items) e.card.querySelector(".missing")?.remove();
    const bump = k => counts.set(k, (counts.get(k) || 0) + 1);
    for (const hit of hits) {
      const row = index.byId.get(hit.id), entry = lookup.get(hit.id);
      const styleOK = category === "all" || entry.tags.includes(category);
      const failed = active.filter(f => !row.fields[f].some(k => selected[f].has(k)));
      if (!failed.length) {
        bump("all");
        entry.tags.forEach(bump);
        if (styleOK) {
          (hit.partial ? near : full).push(entry);
          if (hit.partial) {
            const note = document.createElement("small");
            note.className = "missing";
            note.textContent = "Missing " + hit.missing.map(v => v.includes(":") ? label(...v.split(":")) : v).join(", ");
            entry.card.append(note);
          }
        }
      }
      if (styleOK && failed.length < 2) {
        for (const f of failed.length ? failed : fields) for (const k of row.fields[f]) bump(f + ":" + k);
      }
    }
    $("newest").hidden = !canSort;
    $("newest").setAttribute("aria-pressed", newest);
    $("filters").hidden = false;
    const n = active.reduce((sum,f) => sum + selected[f].size, 0);
    $("filters").textContent = "Filters" + (n ? " · " + n : "");
    for (const b of $("groups").children) {
      const k = b.dataset.group;
      b.firstChild.nodeValue = k === "all" ? "all" : label("style", k);
      b.lastChild.textContent = counts.get(k) || 0;
      b.setAttribute("aria-pressed", category === k);
    }
    const strip = $("groups"), current = strip.querySelector('[aria-pressed="true"]');
    const bounds = strip.getBoundingClientRect(), chip = current.getBoundingClientRect();
    if (chip.left < bounds.left || chip.right > bounds.right)
      strip.scrollLeft += chip.left - bounds.left - (bounds.width - chip.width) / 2;
    for (const b of $("facets").querySelectorAll("button")) {
      const f = b.parentElement.dataset.field, k = b.dataset.key, count = counts.get(f+":"+k) || 0;
      b.lastChild.textContent = count;
      b.setAttribute("aria-pressed", selected[f].has(k));
      b.disabled = !count && !selected[f].has(k);
    }
    $("active").replaceChildren();
    if (similar) {
      const select = document.createElement("select");
      select.setAttribute("aria-label", "Compare by");
      for (const [key, text] of Object.entries(modes)) select.add(new Option(text, key, false, key === by));
      select.onchange = () => navigate(p => select.value === "balanced" ? p.delete("by") : p.set("by", select.value));
      $("active").append(button("Like " + title(lookup.get(similar)) + " ×", () => navigate(p => {
        p.delete("similar");
        p.delete("by");
      })), select);
    }
    for (const f of active) for (const k of selected[f])
      $("active").append(button(label(f,k)+" ×", () => toggle(f,k)));
    $("resultSummary").hidden = !(ranked || active.length || category !== "all");
    $("total").textContent = full.length + (full.length === 1 ? " result" : " results") + (near.length ? " · " + near.length + " partial" : "");
    const list = [...full, ...near], visible = new Set(list);
    for (const e of items) e.card.hidden = !visible.has(e);
    items.splice(0, items.length, ...list, ...original.filter(e => !visible.has(e)));
    const flat = ranked || newest || category !== "all" || active.length;
    for (const [key, section] of sections) {
      const batch = flat ? key === "newest" ? full : [] : full.filter(e => e.tags[0] === key);
      section.hidden = !batch.length;
      section.firstChild.textContent = key !== "newest" ? label("style", key) : newest ? "Newest"
        : similar ? "Similar effects" : ranked ? "Best matches" : category !== "all" ? label("style", category) : "Results";
      if (batch.length) section.lastChild.replaceChildren(...batch.map(e => e.card));
    }
    partial.hidden = !near.length;
    partial.firstChild.textContent = "Partial matches";
    partial.lastChild.replaceChildren(...near.map(e => e.card));
    $("none").hidden = !!list.length;
  }

  function start() {
    makeFilters();
    $("filters").onclick = () => {
      $("facets").hidden = !$("facets").hidden;
      $("filters").setAttribute("aria-expanded", !$("facets").hidden);
    };
    $("clear").onclick = () => navigate(clear);
    $("newest").onclick = () => navigate(p => newest ? p.delete("sort") : p.set("sort","newest"));
    $("groups").onclick = event => {
      const b = event.target.closest("button");
      if (!b) return;
      const k = b.dataset.group;
      navigate(p => k === "all" ? p.delete("category") : p.set("category", k));
    };
    function input() {
      const q = $("search").value;
      navigate(p => q ? p.set("q", q) : p.delete("q"), typing);
      typing = true;
    }
    $("search").oninput = event => { if (!event.isComposing) input(); };
    $("search").oncompositionend = input;
    $("search").onblur = () => { typing = false; };
    $("search").onkeydown = event => { if (event.key === "Enter" && !event.isComposing) event.target.blur(); };
    addEventListener("popstate", () => { typing = false; restore(); follow(); });
    restore();
  }

  function detail(e, about) {
    const row = index.byId.get(e.name), record = row.e, m = e.metadata;
    const box = document.createElement("div");
    box.className = "reference";
    about.after(box);
    const line = text => { const p = document.createElement("p"); p.textContent = text; box.append(p); };
    line(record.identifier + " · CC0 · Script API " + label("script", record.technical.script));
    if (record.technical.inputs.length) line("Inputs · " + record.technical.inputs.join(", "));
    if (record.technical.dependencies.length) line("Includes · " + record.technical.dependencies.join(", "));
    if (m) line(m.learning.en);
    if (m?.origin) line("Spawn at " + label("placement", m.origin));
    const guide = Object.values(terms.guides || {}).find(g => g.effect === e.name);
    if (guide) {
      const details = document.createElement("details");
      for (const [tag, text] of [["summary",guide.title], ["p",guide.principle], ["pre",guide.code],
                                 ["p",guide.tune], ["p",guide.check]]) {
        const element = document.createElement(tag);
        element.textContent = text;
        details.append(element);
      }
      const source = document.createElement("a");
      source.href = "https://github.com/mcbe-dev/particlefx/blob/main/" + guide.source;
      source.textContent = "View implementation";
      source.target = "_blank";
      source.rel = "noopener";
      details.append(source);
      box.append(details);
    }
    const badges = document.createElement("div");
    for (const f of ["purpose","style","shape","motion","placement","element","color","technique"]) {
      for (const k of row.fields[f]) {
        const b = button(label(f,k), () => jump(f,k));
        b.title = f + ":" + k;
        badges.append(b);
      }
    }
    box.append(badges);
    const bedrock = record.review.bedrock;
    line("Human-reviewed particle · AI-written metadata" + " · Bedrock " + label("tested",row.fields.tested[0]) + " " + (bedrock.version || ""));
    const link = (text, path) => {
      const a = document.createElement("a");
      a.href = "https://github.com/mcbe-dev/particlefx/blob/main/" + path;
      a.textContent = text;
      a.target = "_blank";
      a.rel = "noopener";
      box.append(a);
      return a.href;
    };
    const recipe = link("Recipe", "skills/minecraft-particle/library/" + e.name + ".py");
    for (const warning of record.technical.web_warnings || []) line("Web preview · " + warning);
    if (bedrock.evidence) link("Test notes", bedrock.evidence);
    if (bedrock.comparison) {
      const figure = document.createElement("figure"), img = document.createElement("img");
      const caption = document.createElement("figcaption");
      caption.textContent = "Bedrock (left) · WebGL (right) · ~" + bedrock.comparison.seconds.toFixed(2) + " s";
      img.alt = title(e) + " in Bedrock and WebGL after background subtraction";
      img.loading = "lazy";
      img.src = bedrock.comparison.file;
      img.onerror = () => figure.remove();
      figure.append(img,caption);
      box.append(figure);
      link("Frame metrics", "skills/minecraft-particle/" + bedrock.comparison.file.replace(/\.webp$/, ".json"));
    }
    if (record.review.vanilla_reference) line("Vanilla reference · " + record.review.vanilla_reference);
    const ai = button("Copy for AI", async () => {
      const text = JSON.stringify({ ...record, recipe, preview: location.href, guide }, null, 2);
      if (!await copy(text, ai)) {
        box.querySelector("textarea")?.remove();
        const fallback = document.createElement("textarea");
        fallback.readOnly = true;
        fallback.value = text;
        box.append(fallback);
        fallback.select();
      }
    });
    box.append(ai, button("All similar", () => jump("similar",e.name)));
    const best = index.search("similar:" + e.name).slice(0,3);
    if (best.length) line("Related effects");
    for (const result of best) {
      const other = lookup.get(result.id);
      box.append(button(title(other), () => open(other)));
    }
  }
  return { start, detail };
}
