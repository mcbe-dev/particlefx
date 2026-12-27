"""Build the playground into one HTML file: `python web/build.py [--out dist/index.html]`."""
import argparse
import base64
import io
import json
import shutil
import subprocess
import sys
from dataclasses import asdict
from pathlib import Path

WEB = Path(__file__).resolve().parent
ROOT = WEB.parent
sys.path.insert(0, str(ROOT / "skills" / "minecraft-particle" / "tools"))

from fx import LIBRARY, Recipe, dependencies


def recipes():
    paths = {path.stem: path for path in sorted(LIBRARY.glob("*.py"))}
    paths.update((path.stem, path) for path in sorted((ROOT / "candidates").rglob("*.py")))
    return [Recipe(path) for path in paths.values()]


def entry(recipe):
    buffer = io.BytesIO()
    recipe.texture.save(buffer, "PNG")
    return {
        "name": recipe.name,
        "technique": getattr(recipe.module, "TECHNIQUE", None),
        "tags": recipe.tags or ["untagged"],
        "about": recipe.module.__doc__.strip().splitlines()[0],
        "credit": getattr(recipe.module, "CREDIT", None),
        "particle": recipe.particle,
        "preview": asdict(recipe.preview),
        "seconds": recipe.seconds,
        "texture": "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode(),
    }


def addition_order():
    # One history walk, newest additions first. Edits must not promote an effect.
    try:
        paths = subprocess.check_output(
            ["git", "log", "--format=", "--name-only", "--diff-filter=A", "--no-renames",
             "--", "skills/minecraft-particle/library", "candidates"],
            cwd=ROOT, text=True, encoding="utf-8", stderr=subprocess.DEVNULL,
        )
    except (OSError, subprocess.CalledProcessError):
        return {}
    order = {}
    for line in paths.splitlines():
        if line.endswith(".py"):
            order.setdefault(Path(line).stem, len(order))
    return order


def catalog(selection=None):
    order = addition_order() if selection is None else {}
    for recipe in (recipes() if selection is None else selection):
        if getattr(recipe.module, "INTERNAL", False):
            continue
        item = entry(recipe)
        if recipe.name in order:
            item["added"] = order[recipe.name]
        children = dependencies(recipe)
        if children:
            item["children"] = [entry(child) for child in children]
        yield item


def copy_codecs(target):
    target.mkdir(parents=True, exist_ok=True)
    modules = WEB / "node_modules"
    for source, name in [
        (WEB / "optimizer.js", "optimizer.js"),
        (WEB / "codecs.txt", "NOTICE.txt"),
        (modules / "@jsquash/oxipng/LICENSE", "oxipng-license.txt"),
        (modules / "@jsquash/oxipng/codec/pkg/squoosh_oxipng.js", "squoosh_oxipng.js"),
        (modules / "@jsquash/oxipng/codec/pkg/squoosh_oxipng_bg.wasm", "squoosh_oxipng_bg.wasm"),
        (modules / "gifsicle-wasm-browser/LICENSE", "gifsicle-wrapper-license.txt"),
        (modules / "gifsicle-wasm-browser/dist/gifsicle.min.js", "gifsicle.min.js"),
        (modules / "omggif/omggif.js", "omggif.js"),
    ]:
        shutil.copyfile(source, target / name)


def metadata(count):
    title = "particlefx · Minecraft Bedrock Particle Playground"
    description = (f"Explore {count:,} Minecraft Bedrock particle effects in 3D. "
                   "Adjust colors and motion, share a preset, or download the JSON and textures for your resource pack.")
    image = "https://mcbe-dev.github.io/particlefx/share.png"
    alt = "Frost Rune, Phoenix Rise and Lotus Refuge in the particlefx 3D playground."
    return f"""<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="particlefx">
<meta property="og:url" content="https://mcbe-dev.github.io/particlefx/">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{image}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{image}">
<meta name="twitter:image:alt" content="{alt}">"""


def build(with_codecs=False, *, selection=None):
    entries = list(catalog(selection))
    parts = {
        "<!--METADATA-->": metadata(len(entries)) if selection is None else "<title>particlefx</title>",
        "/*STYLE*/": (WEB / "style.css").read_text(encoding="utf-8"),
        "/*RIG*/": (WEB / "rig.js").read_text(encoding="utf-8"),
        "/*ENGINE*/": (WEB / "engine.js").read_text(encoding="utf-8"),
        "/*STAGE*/": (WEB / "stage.js").read_text(encoding="utf-8"),
        "/*GIF*/": (WEB / "gif.js").read_text(encoding="utf-8"),
        "/*DATA*/": json.dumps(entries, separators=(",", ":")).replace("</", "<\\/"),
        "/*APP*/": (WEB / "app.js").read_text(encoding="utf-8"),
        "/*CODECS*/false": json.dumps(with_codecs),
    }
    page = (WEB / "index.html").read_text(encoding="utf-8")
    for mark, text in parts.items():
        page = page.replace(mark, text)
    return page


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--with-codecs", action="store_true", help="Copy browser optimizers installed by npm ci --prefix web")
    parser.add_argument("--out", type=Path, default=ROOT / "dist" / "index.html")
    arguments = parser.parse_args()
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    if arguments.with_codecs:
        copy_codecs(arguments.out.parent / "codecs")
        shutil.copyfile(WEB / "share.png", arguments.out.parent / "share.png")
    arguments.out.write_text(build(arguments.with_codecs),encoding="utf-8", newline="\n")
    print(arguments.out, arguments.out.stat().st_size)
