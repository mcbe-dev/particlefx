"""Build the illustrated guide from the same examples as the CLI and Info panels."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from catalog import SKILL, read

GUIDE = SKILL / "docs" / "techniques.md"
IMAGES = GUIDE.parent / "techniques"


def document(guides):
    lines = ["# Particle techniques", "",
             "These excerpts use variables from the linked sources. Open each complete recipe for its inputs, texture and timing.",
             "Run `python skills/minecraft-particle/tools/fx.py techniques --json` for the same examples as structured data.", ""]
    for key, g in guides.items():
        effect = g["effect"]
        source = g["source"]
        extra = f" · [Script driver](../../../{source})" if source.startswith("web/") else ""
        lines.extend([
            f'## {g["title"]}', "",
            f'[Open {effect}](https://mcbe-dev.github.io/particlefx/#{effect.replace("_", "-")}) · '
            f'[Recipe](../library/{effect}.py){extra}', "",
            f'![{g["view"]} view of {effect} across four samples](techniques/{key}.png)', "",
            g["principle"], "",
            '~~~' + g["language"], g["code"], '~~~', "",
            g["tune"], "", g["check"], "",
        ])
    lines.extend(["## Refresh the examples", "",
                  "Edit [techniques.json](../techniques.json). Run `python skills/minecraft-particle/tools/techniques.py --render` "
                  "after [setting up WebGL capture](../../../README.md#capture-a-webgl-preview). Omit `--render` for text-only changes."])
    return "\n".join(lines) + "\n"


def render(guides):
    IMAGES.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        for key, g in guides.items():
            subprocess.run([sys.executable, Path(__file__).with_name("fx.py"), "preview", g["effect"],
                            "--views", g["view"], "--at", ",".join(map(str, g["times"])),
                            "--size", "192", "--seed", "42", "--zoom", str(g.get("zoom", 1)), "--out", temp], check=True)
            shutil.copyfile(Path(temp) / "1-sheet.png", IMAGES / (key + ".png"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", action="store_true")
    args = parser.parse_args()
    examples = read(SKILL / "techniques.json")
    if args.render:
        render(examples)
    GUIDE.write_text(document(examples), encoding="utf-8", newline="\n")
