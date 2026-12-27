"""Test the two offline search engines against the built public catalog."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/minecraft-particle"
sys.path.insert(0, str(SKILL / "tools"))
from search import Index, load, read

entries, terms = load(ROOT / "dist")
index = Index(entries, terms)
pilot = read(SKILL / "docs/pilot-cases.json")
queries = [" ".join(words) for case in pilot["cases"] for words in case["terms"]]
examples = {
    "불꽃 검기": "cinder_riposte", "fire slash": "cinder_riposte",
    "air bubbles": "diver_exhale", "실명": "effect_blindness",
    "가시 금속": "spike_trap", "회복 장판": "healing_field",
    "shape:slash element:wind": "gale_cut", "두 지점 번개": "arc_chain",
}
queries += list(examples) + [
    "", "mcfx:healing_field", "gale-cut", "ＧＡＬＥ　ＣＵＴ", "purpose:치유", "purpose:힐",
    'placement:"머리 위"', "purpose:attack|counter -element:fire", "color:red|orange",
    "shape:ring shape:cross", "script:usable", "script:optional", "script:required", "script api",
    "technique:direction_z", "technique:flipbook -element:fire", "tested:bedrock", "tested:partial",
    "similar:gale_cut", "similar:flame", "similar:unknown", "similar:gale_cut element:ice",
    "머리 위에 띄울 아이콘", "두 엔티티 사이를 연결하는 전기", "지면에서 솟아오르는 얼음 가시",
    '"healing field"', "night flock", "style:trail", "style:trail -color:green", "adaptive chain",
    "color:invalid", "zzznonexistent", "script:none style:trail", "mcfx:verdant_return",
]
cases = read(SKILL / "docs/search-cases.json")
queries.extend(cases)
queries.extend(f"similar:{key} by:{mode}" for key in ("gale_cut", "arc_chain", "healing_field")
               for mode in ("balanced", *terms["search"]["similarityModes"]))
js = """
const fs = require("node:fs");
const api = require("./web/search.js").create(require("./dist/catalog.json").entries, require("./dist/taxonomy.json"));
const queries = JSON.parse(fs.readFileSync(0, "utf8"));
console.log(JSON.stringify(queries.map(q => [api.parse(q), api.search(q), api.search(q,true)])));
"""
result = subprocess.run(["node", "-e", js], input=json.dumps(queries), cwd=ROOT,
                        encoding="utf-8", capture_output=True, check=True)
for q, (resolved, ranked, newest) in zip(queries, json.loads(result.stdout), strict=True):
    assert resolved == index.parse(q), (q, resolved, index.parse(q))
    for mode, expected in [(False, ranked), (True, newest)]:
        actual = index.search(q, mode)
        if actual != expected:
            mismatch = next(((a, b) for a, b in zip(actual, expected) if a != b), None)
            raise AssertionError((q, mode, len(actual), len(expected), mismatch))


def ids(query):
    return [r["id"] for r in index.search(query) if not r["partial"]]


# Retain the original pilot expectations within its original population.
pilot_index = Index([row for row in entries if row["id"] in pilot["sample"]], terms)
for case in pilot["cases"]:
    if case["expected"]:
        for words in case["terms"]:
            q = " ".join(words)
            matches = [hit["id"] for hit in pilot_index.search(q) if not hit["partial"]]
            assert set(matches[:5]) & set(case["expected"]), q
            assert set(ids(q)) & set(case["expected"]), q
assert set(ids("heal")) == set(ids("회복")) == set(ids("치유"))
assert ids("purpose:힐") == ids("purpose:healing") == ids("purpose:치유")
assert ids("mcfx:healing_field") == ["healing_field"]
assert set(ids("shape:ring shape:cross")) == set(ids("shape:ring")) & set(ids("shape:cross"))
assert "healing_field" in ids("shape:ring shape:cross")
assert ids("초록색 회복 장판")[0] == "healing_field"
assert pilot_index.search("similar:gale_cut")[0]["id"] == "claw_rend"
for q, expected in examples.items():
    assert expected in ids(q)[:5], (q, ids(q)[:5])
assert all("shape:slash" in index.rows[k][2] for k in ids("similar:gale_cut")[:3])
assert "gale_cut" not in ids("similar:gale_cut")
assert not ids("mcfx:verdant_return") and not ids("mcfx:target_cast")
assert set(ids("script:usable")).isdisjoint(ids("script:required"))
assert set(ids("script:usable")) | set(ids("script:required")) == set(index.rows)
assert all("element:fire" not in index.rows[k][2] for k in ids("purpose:attack|counter -element:fire"))
ranks = {}
for query, expected in cases.items():
    assert set(expected) <= index.rows.keys()
    ranks[query] = next((i for i, key in enumerate(ids(query)[:5], 1) if key in expected), 0)
misses = [q for q, rank in ranks.items() if not rank]
print(f"Top five: {len(cases)-len(misses)}/{len(cases)}, "
      f"MRR@5: {sum(1/r for r in ranks.values() if r)/len(cases):.3f}")
print("No complete top-five match:", ", ".join(misses) or "none")
assert not misses, misses
for mode in ("motion", "purpose", "technique"):
    source = index.rows["arc_chain"][1][mode]
    results = ids("similar:arc_chain by:" + mode)
    assert results and all(set(source) & set(index.rows[key][1][mode]) for key in results)
print(f"{len(queries)} queries agree in both orders. Pilot relevance and exclusions passed.")
