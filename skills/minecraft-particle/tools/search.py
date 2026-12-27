"""Offline reference lookup. Keep scoring and parsing in sync with web/search.js."""
import json
import re
import sys
import unicodedata
from pathlib import Path

from catalog import SKILL, GROUPS, approved, compile_catalog, read, write


def norm(text):
    return re.sub(r"[-_\s]+", " ", unicodedata.normalize("NFKC", text).lower()).strip()


def id_of(text):
    return norm(re.sub("^mcfx:", "", text, flags=re.I)).replace(" ", "_")


class Index:
    def __init__(self, entries, terms):
        self.config = terms["search"]
        self.aliases = {}
        for field, group in terms["groups"].items():
            for key, term in group.items():
                for word in (key, *term["label"].values(), *term["aliases"]["en"], *term["aliases"]["ko"]):
                    self.aliases.setdefault(norm(word), {})[field + ":" + key] = None
        self.natural = set(self.aliases)
        self.words = {}
        for word, tags in self.aliases.items():
            for tag in tags:
                self.words.setdefault(tag, []).append(word)
        self.keep = self.natural | set(self.config["literalPhrases"])
        for field, values in self.config["extras"].items():
            for key in values:
                self.aliases.setdefault(key, {})[field + ":" + key] = None
        self.phrases = {norm(k): v for k, v in terms["phrases"].items()}
        self.width = max(len(k.split()) for k in self.keep | self.phrases.keys())
        self.rows = {}
        for e in entries:
            m, tech = e["metadata"] or {}, e["technical"]
            fields = {key: m.get(key, []) for key in GROUPS}
            fields.update(style=e["style"], technique=tech["features"])
            fields["script"] = [tech["script"]] + ([] if tech["script"] == "required" else ["usable"])
            status = e["review"]["bedrock"]["status"]
            fields["tested"] = ["bedrock" if status == "passed" else status]
            tags = {f"{field}:{v}" for field, values in fields.items() for v in values}
            names = [e["id"], *m.get("name", {}).values()]
            keywords = [w for words in m.get("keywords", {}).values() for w in words]
            keywords.extend([*e["style"], self.config["drivers"].get(tech["driver"], ""),
                             "script api" if tech["driver"] else "", *tech["features"]])
            text = [e["summary"], *m.get("description", {}).values()]
            strings = [(norm(word), weight) for words, weight in ((names, 100), (keywords, 20), (text, 10))
                       for word in words]
            tokens = set(re.findall("[a-z0-9가-힣]+", " ".join(s for s, _ in strings)))
            self.rows[e["id"]] = (e, fields, tags, strings, [norm(n) for n in names], tokens)

    def parse(self, query):
        hard, soft, literal, similar, mode = [], [], [], "", "balanced"
        tokens = re.findall(r'-?(?:[a-z]+:)?"[^"]*"|\S+', unicodedata.normalize("NFKC", query), re.I)
        i = 0
        while i < len(tokens):
            raw = tokens[i]
            i += 1
            negative = raw.startswith("-")
            raw = raw.removeprefix("-")
            match = re.fullmatch("([a-z]+):(.+)", raw, re.I)
            if match:
                field, value = match[1].lower(), match[2].replace('"', '')
                if field == "similar":
                    similar = id_of(value)
                elif field == "by" and value in ("balanced", *self.config.get("similarityModes", {})):
                    mode = value
                elif field == "mcfx":
                    hard.append(dict(id=id_of(value), negative=negative))
                else:
                    options = [tag for v in value.split("|") for tag in self.aliases.get(norm(v), ())
                               if tag.startswith(field + ":")]
                    hard.append(dict(any=options, negative=negative))
                continue
            if negative or raw.startswith('"'):
                hard.append(dict(phrase=norm(raw.replace('"', '')), negative=negative))
                continue
            word = norm(raw)
            for end in range(min(i - 1 + self.width, len(tokens)), i, -1):
                part = tokens[i-1:end]
                if any(re.search('^-|[:"]', token) for token in part):
                    continue
                candidate = norm(" ".join(part))
                if candidate in self.keep or candidate in self.phrases:
                    word, i = candidate, end
                    break
            if not word or (len(tokens) > 1 and word in self.config["skip"]):
                continue
            literal.append(word)
            word = self.config.get("synonyms", {}).get(word, word)
            key = word if word in self.natural or word in self.phrases else re.sub(
                "(에서|으로|을|를|의|이|가|에|로|와|과)$", "", word)
            if key in self.phrases:
                soft.extend(dict(word=word, any=[tag]) for tag in self.phrases[key])
            else:
                soft.append(dict(word=word, any=list(self.aliases[key]) if key in self.natural else []))
        return dict(hard=hard, soft=soft, similar=similar, mode=mode, literal=" ".join(literal))

    def similarity(self, left, right, mode):
        weights = self.config.get("similarityModes", {}).get(mode, self.config["similarity"])
        required = {"balanced": [f for f in weights if f != "technique"],
                    "appearance": ["shape", "element", "color"]}.get(mode, [mode])
        if not any(set(left[f]) & set(right[f]) for f in required):
            return 0
        total = 0
        for field, weight in weights.items():
            a, b = set(left[field]), set(right[field])
            if a & b:
                total += int(100 * weight * len(a & b) / len(a | b) + .5)
        return total

    def search(self, query, newest=False):
        parsed = self.parse(query)
        source = self.rows.get(parsed["similar"])
        if parsed["similar"] and not source:
            return []
        results = []
        for row in self.rows.values():
            if row is source:
                continue
            e, fields, tags, strings, names, tokens = row

            def contains(word):
                return next((weight for text, weight in strings if word in text), 0)

            def alias_score(word):
                if (len(word) == 1 or re.fullmatch("[a-z0-9]+", word)) and word not in tokens:
                    return 0
                return min(20, contains(word))

            score = self.similarity(source[1], fields, parsed["mode"]) if source else 0
            if source and not score:
                continue
            matched, missing = [], []
            for h in parsed["hard"]:
                if "any" in h:
                    hit = next((v for v in h["any"] if v in tags), None)
                elif "id" in h:
                    hit = e["id"] == h["id"] and e["identifier"]
                else:
                    hit = contains(h["phrase"]) and h["phrase"]
                if bool(hit) == h["negative"]:
                    break
                if hit:
                    matched.append(hit)
                    if "id" in h:
                        score += 1000
            else:
                if parsed["literal"] in names:
                    score += 1000 if parsed["literal"] == names[0] else 500
                for part in parsed["soft"]:
                    word, options = part["word"], part["any"]
                    found = [t for t in options if t in tags]
                    lexical = max(alias_score(w) for t in options for w in self.words[t]) if options else contains(word)
                    points = max([lexical] + [self.config["weights"][t.split(":")[0]] for t in found])
                    if points:
                        score += points
                        matched.extend(found or [word])
                    else:
                        missing.append(options[0] if len(options) == 1 else word)
                if 2 * len(missing) > len(parsed["soft"]):
                    continue
                results.append(dict(id=e["id"], score=score, matched=matched, missing=missing,
                                    partial=bool(missing), added=e["added"]))
        return sorted(results, key=lambda r: (r["partial"], r["added"] if newest and r["added"] is not None
                                             else sys.maxsize, -r["score"], r["id"]))


def load(directory=None):
    if directory is None:
        directory = SKILL / "tools" / "__pycache__" / "references"
        files = [directory / name for name in ("catalog.json", "taxonomy.json")]
        sources = [SKILL, *(SKILL / name for name in ("library", "metadata", "taxonomy", "schemas", "tools"))]
        built = min((f.stat().st_mtime_ns if f.exists() else 0) for f in files)
        if not built or any(
            path.stat().st_mtime_ns > built
            for folder in sources for path in [folder, *folder.glob("*.py"), *folder.glob("*.json")]
        ):
            index, terms = compile_catalog(approved())
            write(directory, index, terms)
            return index["entries"], terms
    return read(directory / "catalog.json")["entries"], read(directory / "taxonomy.json")


def register(commands):
    for name in ("search", "similar", "inspect", "taxonomy", "techniques"):
        p = commands.add_parser(name, help=f"{name} in the approved reference catalog")
        p.add_argument("value", nargs="?" if name in ("search", "taxonomy", "techniques") else None, default="")
        p.add_argument("--catalog", type=Path, help="directory containing a prebuilt catalog and taxonomy")
        p.add_argument("--json", action="store_true")
        p.add_argument("--lang", choices=("ko", "en"), default="en")
        if name == "similar":
            p.add_argument("--by", choices=("balanced", *read(SKILL / "search-config.json")["similarityModes"]),
                           default="balanced")
        if name in ("search", "similar"):
            p.add_argument("--limit", type=int, default=10)
            p.add_argument("--sort", choices=("relevance", "newest"), default="relevance")
            p.add_argument("--strict", action="store_true", help="omit partial matches")
            for field in (*GROUPS, "script", "tested"):
                p.add_argument("--" + field, action="append", default=[])
        p.set_defaults(lookup=True)


def run(args):
    entries, terms = load(args.catalog)
    records = {e["id"]: e for e in entries}
    key = id_of(args.value)
    if args.command in ("inspect", "similar") and key not in records:
        raise SystemExit(f"Unknown effect: {args.value}")
    if args.command == "techniques":
        guides = terms.get("guides", {})
        data = {k: g for k, g in guides.items() if not key or key in (k, g["effect"])}
        if not data:
            raise SystemExit("No matching guide. Run techniques without a name to list examples.")
        if not args.json:
            for topic, g in data.items():
                print(f"{topic} · {g['title']} ({g['effect']})")
                if key:
                    print(g["principle"], g["code"], g["tune"], g["check"], g["source"], sep="\n\n")
            return 0
    elif args.command == "taxonomy":
        if args.value and args.value not in GROUPS:
            raise SystemExit(f"Unknown group: {args.value}")
        data = terms["groups"][args.value] if args.value else terms
    elif args.command == "inspect":
        data = records[key]
    else:
        if args.limit < 1:
            raise SystemExit("--limit must be positive")
        index = Index(entries, terms)
        query = "similar:" + key + " by:" + args.by if args.command == "similar" else args.value
        for field in (*GROUPS, "script", "tested"):
            for option in getattr(args, field):
                query += f' {field}:"{option}"'
        query = query.strip()
        hits = [r for r in index.search(query, args.sort == "newest") if not args.strict or not r["partial"]]
        data = dict(query=query, resolved=index.parse(query), total=len(hits), results=hits[:args.limit])
        for r in data["results"]:
            e = records[r["id"]]
            m = e["metadata"]
            r.update(name=m["name"][args.lang] if m else e["id"].replace("_", " ").title(),
                     description=m["description"][args.lang] if m else e["summary"],
                     particle_license=e["particle_license"], recipe=f"library/{e['id']}.py")
        if not args.json:
            for r in data["results"]:
                suffix = " (missing " + ", ".join(r["missing"]) + ")" if r["missing"] else ""
                print(f"{r['id']} · {r['name']}{suffix}\n  {r['description']}")
            print(f"{len(hits)} matches")
            return 0
    print(json.dumps(data, ensure_ascii=False, indent=None if args.json else 2))
    return 0
