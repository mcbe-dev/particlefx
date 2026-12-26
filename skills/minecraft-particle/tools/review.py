"""Build a private, offline review of a numbered subset of particlefx drafts."""
import argparse
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "web"))
import build


def render(batch):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", batch["id"]) or not batch["items"]:
        raise ValueError("Expected a batch ID and at least one draft")
    drafts, numbers, names = [], set(), set()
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
        path = ROOT / "candidates" / (name + ".py")
        drafts.append(build.Recipe(path if path.exists() else build.LIBRARY / path.name))
        numbers.add(number)
        names.add(name)

    page = build.build(selection=drafts)
    entries = json.JSONDecoder().raw_decode(page.split("const PARTICLES = ", 1)[1])[0]
    if [entry["name"] for entry in entries] != [d["name"] for d in batch["items"]]:
        raise ValueError("Review order differs from compiled catalog")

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
    replace('entry.scene = playback(simulation(entry.particle, entry.preview, entry.sheet, entry, entry.thumbnail))(0.7);', '')
    replace('watcher.observe(entry.card);', '')
    replace('entry.sheet = sheetOf(entry);', '')
    replace('PARTICLES.sort((a, b) => a.tags[0].localeCompare(b.tags[0]));', '')
    replace('function step(by) {', 'function step(by) {return $(by===1?"forward":"backone").click();')
    replace('function share() {', 'function share() {return;')
    replace('if (event.target.tagName === "INPUT") return;', 'if (event.target.closest("input,textarea,.pop")) return;')
    replace('      close();\n    });', '      $("close").click();\n    });')
    replace('item.technique === "shackle" ? 0 : 0.5', '0')
    code = 'const batch=' + json.dumps(batch).replace('<', r'\u003c') + ';\n' + part('js')
    replace('    follow();\n    requestAnimationFrame(frame);', code + '\nrequestAnimationFrame(frame);')
    return page


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    batch = json.loads(args.manifest.read_text("utf-8-sig"))
    page = render(batch)
    target = args.out or ROOT / "out" / (batch["id"] + ".html")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf8")
    print(target)
