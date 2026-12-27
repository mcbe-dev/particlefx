"""Build a private, offline review keyed by particle identifier."""
import argparse
import hashlib
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "web"))
import build
import catalog
import feedback


def revision(recipe_bytes, metadata_bytes=None):
    content = recipe_bytes.replace(b"\r\n", b"\n")
    if metadata_bytes is not None:
        content += b"\0metadata\0" + metadata_bytes.replace(b"\r\n", b"\n")
    return hashlib.sha256(content).hexdigest()[:16]


def library_batch():
    items = []
    sources = {}
    for recipe, _ in catalog.approved():
        data = catalog.read(catalog.annotation_path(recipe))
        sources[recipe.name] = recipe.path
        items.append(dict(name=recipe.name, title=data["name"]["ko"], desc=data["description"]["ko"],
                          group=data["purpose"][0], number=len(items) + 1))
    return dict(id="metadata-v1", title="ParticleFX · 분류 검토", items=items, annotations=True), sources


def render(batch, sources=None):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", batch["id"]) or not batch["items"]:
        raise ValueError("Expected a batch ID and at least one draft")
    drafts, numbers, names = [], set(), set()
    groups = catalog.taxonomy()["groups"]
    for item in batch["items"]:
        name, number = item["name"], item["number"]
        if not re.fullmatch(r"[a-z0-9_]+", name) or name in names:
            raise ValueError(f"Invalid or duplicate recipe {name}")
        if type(number) is not int or number < 1 or number in numbers:
            raise ValueError(f"Invalid or duplicate number {number}")
        if item.get("url") and not item["url"].startswith("https://"):
            raise ValueError("Use an HTTPS reference")
        if not item["title"] or not item["desc"]:
            raise ValueError(f"Missing review text for {name}")
        item.setdefault("group", "시안")
        item.setdefault("origin", item["group"])
        item.setdefault("ref", "참고 자료")
        path = sources[name] if sources is not None else ROOT / "candidates" / (name + ".py")
        if sources is not None and not path.is_file():
            raise FileNotFoundError(path)
        recipe = build.Recipe(path if path.exists() else build.LIBRARY / path.name)
        sidecar = catalog.annotation_path(recipe)
        item.pop("metadata", None)
        # A frozen legacy queue entry has a recipe-only revision. Keep its votes valid.
        legacy = sources is not None and item.get("revision") and not item.get("annotated")
        if not legacy or sidecar.is_file():
            item["metadata"] = catalog.annotation(recipe, groups)
        actual = revision(recipe.path.read_bytes(), sidecar.read_bytes() if sidecar.is_file() else None)
        if sources and item.get("revision", actual) != actual:
            raise ValueError(f"Frozen revision changed: {name}")
        item["revision"] = actual
        item["styles"] = recipe.tags
        drafts.append(recipe)
        numbers.add(number)
        names.add(name)

    page = build.build(selection=drafts)
    entries = json.JSONDecoder().raw_decode(page.split("const PARTICLES = ", 1)[1])[0]
    if [entry["name"] for entry in entries] != [d["name"] for d in batch["items"]]:
        raise ValueError("Review order differs from compiled catalog")
    for entry, item in zip(entries, batch["items"]):
        item["identifier"] = entry["particle"]["particle_effect"]["description"]["identifier"]
    if len({item["identifier"] for item in batch["items"]}) != len(entries):
        raise ValueError("Duplicate particle identifier")

    def part(ext):
        return (HERE / "review" / ("aside." + ext)).read_text("utf8")

    def replace(old, new):
        nonlocal page
        if page.count(old) != 1:
            raise RuntimeError(f"Check the particlefx review integration at {old!r}")
        page = page.replace(old, new)

    # Only adapt the private viewer shell. The engine, camera and simulation stay shared.
    page = re.sub(r'<link [^>]*fonts\.g(?:oogleapis|static)[^>]*>', '', page)
    replace('<html lang="en">', '<html lang="ko">')
    replace('<title>particlefx</title>', '<title>' + html.escape(batch["title"]) + ' · particlefx</title>')
    replace('</head>', '<style>' + part('css') + '</style></head>')
    replace('<body>', '<body><noscript>다운로드한 HTML을 Chrome으로 열어 주세요. 실시간 재생과 검토에는 JavaScript가 필요합니다.</noscript>')
    replace('<div class="side">', part('html') + '<div class="side">')
    replace('watcher.observe(entry.card);', '')
    # The review jumps synchronously between drafts and has no thumbnail grid.
    replace('PARTICLES.sort((a, b) => a.tags[0].localeCompare(b.tags[0]));', 'await Promise.all(PARTICLES.map(loadImages));')
    replace('function step(by) {', 'function step(by) {return $(by===1?"forward":"backone").click();')
    replace('function share() {', 'function share() {return;')
    replace('if (event.target.tagName === "INPUT") return;', 'if (event.target.closest("input,textarea,.pop")) return;')
    replace('      close();\n    });', '      $("close").click();\n    });')
    replace('item.technique === "shackle" ? 0 : 0.5', '0')
    batch = dict(batch, reasons={} if batch.get('annotations') else feedback.reasons())
    code = 'const batch=' + json.dumps(batch).replace('<', r'\u003c') + ';\n' + part('js')
    replace('    follow();\n    requestAnimationFrame(frame);', code + '\nrequestAnimationFrame(frame);')
    return page


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, nargs="?")
    parser.add_argument("--metadata", action="store_true", help="private review of the approved catalog")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if args.metadata == bool(args.manifest):
        parser.error("provide a manifest or --metadata")
    batch, sources = library_batch() if args.metadata else (catalog.read(args.manifest), None)
    page = render(batch, sources)
    target = args.out or ROOT / "out" / (batch["id"] + ".html")
    if target.resolve().is_relative_to((ROOT / "dist").resolve()):
        parser.error("Keep private reviews outside dist/")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf8")
    print(target)
