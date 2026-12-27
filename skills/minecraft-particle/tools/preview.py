"""Reproducible snapshots from the playground's WebGL renderer."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageDraw

from fx import LIBRARY, Recipe, dependencies

ROOT = LIBRARY.parents[2]
WEB = ROOT / "web"
VIEWS = ("front", "diagonal", "top", "first")


def views(value):
    names = value.split(",")
    if len(set(names)) != len(names) or not set(names) <= set(VIEWS):
        raise argparse.ArgumentTypeError("Choose distinct views from " + ",".join(VIEWS))
    return names


def times(value):
    values = [float(t) for t in value.split(",")]
    if not 1 <= len(values) <= 32 or not all(0 <= t <= 60 for t in values):
        raise argparse.ArgumentTypeError("Use 1–32 timestamps between 0 and 60 seconds")
    return values


def register(commands):
    p = commands.add_parser("preview", help="capture a recipe with the WebGL playground renderer")
    p.add_argument("recipes", nargs=1, help="library name, mcfx: identifier or trusted .py path")
    p.add_argument("--views", type=views, default=list(VIEWS))
    group = p.add_mutually_exclusive_group()
    group.add_argument("--at", type=times, help="comma-separated times in seconds")
    group.add_argument("--frames", type=int, default=6)
    p.add_argument("--seconds", type=float, help="sample window (default one playback cycle)")
    p.add_argument("--size", type=int, default=224, help="square frame size in pixels")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--fps", type=int, default=60, help="simulated browser frame rate")
    p.add_argument("--model", choices=["auto", "none", "player", "one", "two"], default="auto")
    p.add_argument("--path", choices=["still", "wave", "orbit", "pulse", "slide"])
    p.add_argument("--span", type=float, default=4)
    p.add_argument("--zoom", type=float, default=1)
    p.add_argument("--scenery", choices=["dusk", "day", "night", "cave", "white"], default="dusk")
    p.add_argument("--transparent", action="store_true", help="isolate the effect without model or floor")
    p.add_argument("--out", type=Path, help="private output directory")
    p.add_argument("--json", action="store_true", help="also print the manifest as JSON")
    p.set_defaults(capture=True)


def contact_sheet(report, folder):
    size = report["settings"]["size"]
    count = len(report["times"])
    names = report["settings"]["views"]
    for i, track in enumerate(report["tracks"], 1):
        sheet = Image.new("RGB", (count * (size + 2), len(names) * (size + 22)), "#101117")
        draw = ImageDraw.Draw(sheet)
        for row, view in enumerate(names):
            for col, frame in enumerate(track["samples"]):
                x, y = col * (size + 2), row * (size + 22)
                draw.text((x + 3, y + 3), f"{view}  {frame['time']:.2f}s", "#ebefff")
                with Image.open(folder / frame["views"][view]["file"]) as src:
                    tile = src.convert("RGBA")
                    sheet.paste(tile, (x, y + 20), tile)
        track["sheet"] = f"{i}-sheet.png"
        sheet.save(folder / track["sheet"])


def render(entries, settings, folder):
    folder.mkdir(parents=True, exist_ok=True)
    payload = dict(entries=entries, settings=settings, out=str(folder.resolve()))
    try:
        result = subprocess.run(["node", str(WEB / "capture.cjs")], input=json.dumps(payload),
                                encoding="utf-8", stdout=subprocess.PIPE)
    except FileNotFoundError as exc:
        raise SystemExit("Install Node.js to use the web renderer") from exc
    if result.returncode:
        raise SystemExit("WebGL capture failed. Run npm ci --prefix web and "
                         "node web/node_modules/playwright-core/cli.js install chromium from the repo root.")
    return json.loads(result.stdout)


def run(args):
    if not (1 <= args.frames <= 32 and 96 <= args.size <= 512 and 1 <= args.fps <= 120
            and 0 <= args.seed <= 0xffffffff and 0.5 <= args.span <= 12 and 0.5 <= args.zoom <= 3):
        raise SystemExit("Expected 1–32 frames, size 96–512, fps 1–120, uint32 seed, span 0.5–12 and zoom 0.5–3")
    if args.seconds is not None and (args.at or not 0 < args.seconds <= 60):
        raise SystemExit("Use --seconds in (0, 60] with --frames only")
    if not (WEB / "capture.cjs").is_file():
        raise SystemExit("WebGL preview requires the ParticleFX repository, including web/")
    sys.path.insert(0, str(WEB))
    from build import render_entry

    recipes = [Recipe(name.removeprefix("mcfx:")) for name in args.recipes]
    folder = args.out or Path("out/preview") / recipes[0].name
    if folder.resolve().is_relative_to((ROOT / "dist").resolve()):
        raise SystemExit("Keep preview output outside dist/")
    entries = [render_entry(recipe, dependencies(recipe)) for recipe in recipes]
    keys = "frames seconds at views fps size seed model path span zoom scenery transparent"
    settings = {key: getattr(args, key) for key in keys.split()}
    report = render(entries, settings, folder)
    report.update(schema_version=1, renderer="ParticleFX WebGL", settings=settings)
    for i, (recipe, track) in enumerate(zip(recipes, report["tracks"], strict=True), 1):
        track.update(name=recipe.name, source=args.recipes[i-1], textures=[])
        for layer in [recipe, *dependencies(recipe)]:
            file = f"{i}-{layer.name}-texture.png"
            layer.texture.save(folder / file)
            track["textures"].append(file)
    contact_sheet(report, folder)
    manifest = folder / "manifest.json"
    body = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
    manifest.write_text(body + "\n", encoding="utf8")
    print(body if args.json else manifest)
    return 0
