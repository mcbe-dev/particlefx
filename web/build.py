"""Build the playground into one HTML file: `python web/build.py [--out dist/index.html]`."""
import argparse
import base64
import io
import json
import shutil
import sys
from dataclasses import asdict
from pathlib import Path

WEB = Path(__file__).resolve().parent
ROOT = WEB.parent
sys.path.insert(0, str(ROOT / "skills" / "minecraft-particle" / "tools"))

from fx import LIBRARY, Recipe, dependencies
import catalog as references
import bedrock


def recipes(*, drafts=False):
    paths = {path.stem: path for path in sorted(LIBRARY.glob("*.py"))}
    if drafts:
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


def catalog(selection=None, public_dir=None):
    if selection is not None:
        if public_dir is not None:
            raise ValueError("Private selections cannot produce a public catalog")
        for recipe in selection:
            if not getattr(recipe.module, "INTERNAL", False):
                yield render_entry(recipe, dependencies(recipe))
        return

    rows = list(references.approved())
    index, terms = references.compile_catalog(rows)
    for (recipe, children), record in zip(rows, index["entries"], strict=True):
        item = render_entry(recipe, children)
        item["particle_license"] = record["particle_license"]
        item["technical"] = record["technical"]
        item["review"] = record["review"]
        if record["added"] is not None:
            item["added"] = record["added"]
        item["metadata"] = record["metadata"]
        yield item
    if public_dir is not None:
        references.write(public_dir, index, terms)


def render_entry(recipe, children):
    item = entry(recipe)
    if children:
        item["children"] = [entry(child) for child in children]
    return item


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


def renderer_bundle():
    """Standalone renderer with no gallery data or host page dependencies."""
    license_text = (ROOT / "LICENSE").read_text(encoding="utf8")
    sources = [(WEB / name).read_text(encoding="utf8")
               for name in ("engine.js", "rig.js", "stage.js", "preview.js", "sdk.js")]
    return ("/*\n" + license_text + "\n*/\n(() => {\nconst module = undefined;\n"
            + "\n".join(sources) + "\nwindow.ParticleFX = ParticleFX;\n})();\n")


def build(with_codecs=False, *, selection=None, public_dir=None):
    entries = list(catalog(selection, public_dir))
    if public_dir is not None:
        (public_dir / "particlefx.js").write_text(renderer_bundle(), encoding="utf8", newline="\n")
        for item in entries:
            sample = item["review"]["bedrock"].get("comparison")
            if sample:
                dest = public_dir / sample["file"]
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(LIBRARY.parent / sample["file"], dest)
    terms = references.taxonomy() if selection is None else None
    if terms:
        terms["particleNotice"] = (LIBRARY / "LICENSE").read_text(encoding="utf8")
    parts = {
        "<!--LICENSE-->": "<!--\n" + (ROOT / "LICENSE").read_text(encoding="utf-8") + "-->",
        "/*SEARCH*/": (WEB / "search.js").read_text(encoding="utf-8"),
        "/*SDK*/": (WEB / "sdk.js").read_text(encoding="utf-8"),
        "/*ASSETS*/": (WEB / "assets.js").read_text(encoding="utf-8"),
        "/*EDITOR*/": (WEB / "editor.js").read_text(encoding="utf-8"),
        "/*SUPPORT*/": json.dumps(dict(components=sorted(bedrock.COMPONENTS), math=sorted(bedrock.MATH))),
        "/*PACK*/": (WEB / "pack.js").read_text(encoding="utf-8"),
        "/*COMPOSER*/": (WEB / "composer.js").read_text(encoding="utf-8"),
        "/*STUDIO*/": (WEB / "studio.js").read_text(encoding="utf-8"),
        "/*COMPARE*/": (WEB / "compare.js").read_text(encoding="utf-8"),
        "/*BROWSE*/": (WEB / "browse.js").read_text(encoding="utf-8"),
        "/*TERMS*/": json.dumps(terms, separators=(",", ":")).replace("</", "<\\/"),
        "<!--METADATA-->": metadata(len(entries)) if selection is None else "<title>particlefx</title>",
        "/*STYLE*/": (WEB / "style.css").read_text(encoding="utf-8"),
        "/*RIG*/": (WEB / "rig.js").read_text(encoding="utf-8"),
        "/*ENGINE*/": (WEB / "engine.js").read_text(encoding="utf-8"),
        "/*PREVIEW*/": (WEB / "preview.js").read_text(encoding="utf-8"),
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
    parser.add_argument("--drafts", action="store_true", help="Private preview including candidates, under out/")
    parser.add_argument("--out", type=Path)
    arguments = parser.parse_args()
    if arguments.out is None:
        arguments.out = ROOT / ("out/drafts.html" if arguments.drafts else "dist/index.html")
    if arguments.drafts and arguments.out.resolve().is_relative_to((ROOT / "dist").resolve()):
        parser.error("Use a private path outside dist/ for --drafts")
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    if arguments.with_codecs:
        copy_codecs(arguments.out.parent / "codecs")
        shutil.copyfile(WEB / "share.png", arguments.out.parent / "share.png")
    page = build(arguments.with_codecs, selection=recipes(drafts=True) if arguments.drafts else None,
                 public_dir=None if arguments.drafts else arguments.out.parent)
    arguments.out.write_text(page, encoding="utf-8", newline="\n")
    print(arguments.out, arguments.out.stat().st_size)
