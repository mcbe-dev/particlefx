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
    for command, help_text in (("preview", "capture one recipe"), ("compare", "compare 2–4 recipes"),
                               ("audit", "check visibility and timing")):
        parser = commands.add_parser(command, help=help_text + " with the playground renderer")
        parser.add_argument("recipes", nargs="+" if command == "compare" else 1,
                            help="library name, mcfx: identifier or trusted .py path")
        capture_options(parser)
        if command == "audit":
            parser.set_defaults(frames=12)
            parser.add_argument("--repair", action="store_true", help="audit a corrected JSON copy without editing source")
            parser.add_argument("--slow-fps", type=int, default=15)
            parser.add_argument("--check-yaw", action="store_true", help="compare yaw 0 and 90 around the emitter")


def capture_options(p):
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
    p.add_argument("--yaw", type=float, help="set the recipe variable.yaw in degrees")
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


def compare(report, folder):
    size = report["settings"]["size"]
    tracks = report["tracks"]
    report["comparisons"] = {}
    for view in report["settings"]["views"]:
        width = len(report["times"]) * (size + 2)
        sheet = Image.new("RGB", (width, len(tracks) * (size + 48)), "#101117")
        draw = ImageDraw.Draw(sheet)
        for row, track in enumerate(tracks):
            y = row * (size + 48)
            draw.text((4, y + 3), f"{row + 1}. {track['name']} / {view}", "#3ee07a")
            for col, frame in enumerate(track["samples"]):
                x = col * (size + 2)
                draw.text((x + 4, y + 22), f"{frame['time']:.2f}s", "#ebefff")
                with Image.open(folder / frame["views"][view]["file"]) as src:
                    tile = src.convert("RGBA")
                    sheet.paste(tile, (x, y + 42), tile)
        name = f"compare-{view}.png"
        sheet.save(folder / name)
        report["comparisons"][view] = name
    for track in tracks:
        samples = track["samples"]
        track["metrics"] = {
            "repeat_seconds": track["repeat"],
            "peak_sprites": max(s["particles"] for s in samples),
            "peak_visible_pixels": max(v["pixels"] for s in samples for v in s["views"].values()),
            "max_center_span_blocks": max((hi - lo for s in samples for lo, hi in (s["bounds"] or [])), default=0),
        }
        track["difference_from_first"] = {k: v - tracks[0]["metrics"][k] for k, v in track["metrics"].items()}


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
    if args.command == "compare" and not 2 <= len(args.recipes) <= 4:
        raise SystemExit("Choose two to four recipes to compare")
    if not (1 <= args.frames <= 32 and 96 <= args.size <= 512 and 1 <= args.fps <= 120
            and 0 <= args.seed <= 0xffffffff and 0.5 <= args.span <= 12 and 0.5 <= args.zoom <= 3):
        raise SystemExit("Expected 1–32 frames, size 96–512, fps 1–120, uint32 seed, span 0.5–12 and zoom 0.5–3")
    if args.seconds is not None and (args.at or not 0 < args.seconds <= 60):
        raise SystemExit("Use --seconds in (0, 60] with --frames only")
    if args.yaw is not None and not -360 <= args.yaw <= 360:
        raise SystemExit("Expected yaw between -360 and 360 degrees")
    if args.command == "audit":
        if not 1 <= args.slow_fps < args.fps:
            raise SystemExit("Choose --slow-fps below --fps")
        if args.at and any(b <= a for a, b in zip(args.at, args.at[1:])):
            raise SystemExit("Audit timestamps must be in increasing order")
        if args.check_yaw and args.yaw not in (None, 0):
            raise SystemExit("--check-yaw uses a baseline yaw of zero")
        if args.check_yaw:
            args.yaw = 0
    if not (WEB / "capture.cjs").is_file():
        raise SystemExit("WebGL preview requires the ParticleFX repository, including web/")
    sys.path.insert(0, str(WEB))
    from build import render_entry

    recipes = [Recipe(name.removeprefix("mcfx:")) for name in args.recipes]
    folder = args.out or (Path("out/compare") if args.command == "compare" else Path("out") / args.command / recipes[0].name)
    if folder.resolve().is_relative_to((ROOT / "dist").resolve()):
        raise SystemExit("Keep preview output outside dist/")
    fixes = []
    if args.command == "audit" and args.repair:
        from quality import repair
        recipes[0], fixes = repair(recipes[0])
    entries = [render_entry(recipe, dependencies(recipe)) for recipe in recipes]
    keys = "frames seconds at views fps size seed model path span zoom scenery transparent yaw"
    settings = {key: getattr(args, key) for key in keys.split()}
    if args.command == "audit":
        effect = json.dumps(entries[0]["particle"])
        auto_yaw = args.yaw in (None, 0) and ("v.yaw" in effect or "variable.yaw" in effect)
        settings.update(audit=True, checkYaw=args.check_yaw or auto_yaw)
        if settings["checkYaw"]:
            settings["yaw"] = 0
    report = render(entries, settings, folder)
    report.update(schema_version=1, renderer="ParticleFX WebGL", settings=settings)
    for i, (recipe, track) in enumerate(zip(recipes, report["tracks"], strict=True), 1):
        track.update(name=recipe.name, source=args.recipes[i-1], textures=[])
        for layer in [recipe, *dependencies(recipe)]:
            file = f"{i}-{layer.name}-texture.png"
            layer.texture.save(folder / file)
            track["textures"].append(file)
    contact_sheet(report, folder)
    if args.command == "compare":
        compare(report, folder)
    if args.command == "audit":
        from quality import assess
        slow_settings = dict(settings, fps=args.slow_fps, at=report["times"], checkYaw=False)
        slow = render(entries, slow_settings, folder / "slow")
        slow["settings"] = slow_settings
        report["quality"] = assess(recipes[0], report, slow)
        if fixes:
            filename = "repaired.particle.json"
            (folder / filename).write_text(json.dumps(recipes[0].particle, indent=2) + "\n", encoding="utf8")
            report["repair"] = {"changes": fixes, "file": filename, "source_changed": False,
                                "passed": not report["quality"]["errors"]}
        report["slow_samples"] = slow["tracks"][0]["samples"]
        for sample in report["slow_samples"]:
            for view in sample["views"].values():
                view["file"] = "slow/" + view["file"]
    manifest = folder / "manifest.json"
    body = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
    manifest.write_text(body + "\n", encoding="utf8")
    if args.json and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    print(body if args.json else manifest)
    if args.command == "audit":
        result = report["quality"]
        if not args.json:
            if fixes:
                print("Checked repaired.particle.json. Source unchanged.", *fixes, sep="\n")
            for message in result["errors"]:
                print("error:", message)
            for warning in result["warnings"]:
                print("warning:", warning["code"], warning["view"] or "", warning["message"])
            print(f"{result['visible_samples']}/{result['sample_count']} visible samples, "
                  f"{result['slow_visible_samples']} visible at {result['slow_fps']} fps")
        return int(bool(result["errors"]))
    return 0
