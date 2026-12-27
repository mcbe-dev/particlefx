"""Render, check and export particle recipes. Run `python fx.py --help`."""
import argparse
import importlib.util
import json
import shutil
import sys
from dataclasses import replace
from pathlib import Path

from PIL import Image, ImageDraw

from billboard import compile_billboard
from molang import MolangError
from sim import SUPPORTED, TICK, Preview, Scene, crop, play

LIBRARY = Path(__file__).resolve().parent.parent / "library"
STYLES = json.loads(Path(__file__).with_name("styles.json").read_text(encoding="utf-8"))
MATERIALS = {"particles_alpha", "particles_blend", "particles_add", "particles_opaque"}


class Recipe:
    def __init__(self, path):
        path = Path(path)
        path = path if path.suffix == ".py" else LIBRARY / f"{path}.py"
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.path, self.name, self.module = path, path.stem, module
        self.particle, self.texture = compile_billboard(module.PARTICLE), module.texture()
        self.preview = Preview(**getattr(module, "PREVIEW", {}))
        self.tags = getattr(module, "TAGS", STYLES.get(self.name, []))
        if (not isinstance(self.tags, (tuple, list)) or
                any(not isinstance(tag, str) or not tag.isalpha() or not tag.islower() for tag in self.tags) or
                len(set(self.tags)) != len(self.tags) or "all" in self.tags):
            raise ValueError(f"{self.name}: use distinct lowercase style tags")
        if not self.tags and path.resolve().parent == LIBRARY.resolve():
            raise ValueError(f"{self.name}: library recipes need visual style tags")
        self.reference = getattr(module, "REFERENCE", None)
        self.seconds = getattr(module, "SECONDS", 3.0)

    @property
    def material(self):
        return self.particle["particle_effect"]["description"]["basic_render_parameters"]


def frames_used(particle_file, texture, preview, seconds=6):
    scene, seen = Scene(particle_file, preview, 7), {}
    for _ in range(round(seconds / TICK)):
        scene.step()
        for particle in scene.particles:
            seen.setdefault((particle.frame, particle.rect), None)
    return [crop(texture, particle_file, rect) for _, rect in sorted(seen)]


def sprite_row(frames, cell=72):
    row = Image.new("RGBA", (max(1, len(frames)) * (cell + 4), cell), (70, 86, 104, 255))
    for index, frame in enumerate(frames):
        zoom = cell / max(frame.size)
        size = max(1, round(frame.width * zoom)), max(1, round(frame.height * zoom))
        row.alpha_composite(frame.resize(size, Image.Resampling.NEAREST), (index * (cell + 4), 0))
    return row


def stack(rows, gap=8):
    sheet = Image.new("RGBA", (max(row.width for row in rows), sum(row.height + gap for row in rows)), (30, 34, 40, 255))
    y = 0
    for row in rows:
        sheet.paste(row, (0, y))
        y += row.height + gap
    return sheet


def moments(frames, count=8):
    picks = [frames[round(i * (len(frames) - 1) / (count - 1))] for i in range(count)]
    row = Image.new("RGBA", (sum(f.width + 4 for f in picks), picks[0].height), (30, 34, 40, 255))
    x = 0
    for frame in picks:
        row.paste(frame, (x, 0))
        x += frame.width + 4
    return row


def label(image, text):
    out = Image.new("RGBA", (image.width, image.height + 14), (30, 34, 40, 255))
    out.paste(image, (0, 14))
    ImageDraw.Draw(out).text((2, 1), text, fill="white")
    return out


def save_gif(frames, path):
    frames[0].convert("RGB").save(path, save_all=True, append_images=[f.convert("RGB") for f in frames[1:]],
                                  duration=round(2000 * TICK), loop=0)


def problems(recipe):
    found, effect = [], recipe.particle["particle_effect"]
    components = {key.removeprefix("minecraft:"): value for key, value in effect["components"].items()}
    identifier = effect["description"]["identifier"]
    if ":" not in identifier or identifier.startswith("minecraft:"):
        found.append(f"identifier {identifier!r} needs its own namespace")
    if recipe.material["material"] not in MATERIALS:
        found.append(f"unknown material {recipe.material['material']!r}")
    billboard = components["particle_appearance_billboard"]
    direction = billboard.get("direction", {})
    if direction.get("mode") == "custom_direction":
        found.append("use direction.mode = custom and store the vector in direction.custom_direction")
    vector = direction.get("custom_direction")
    if direction.get("mode") == "custom" and (not isinstance(vector, (list, tuple)) or len(vector) != 3):
        found.append("custom_direction needs three components")
    texture, uv = recipe.texture, billboard.get("uv", {})
    if (uv.get("texture_width"), uv.get("texture_height")) != texture.size:
        found.append(f"uv texture size {uv.get('texture_width')}x{uv.get('texture_height')} != image {texture.size}")
    if recipe.material["material"] == "particles_alpha":
        soft = {a for _, (_, _, _, a) in texture.getcolors(1 << 20) if 0 < a < 255}
        if soft:
            found.append("particles_alpha previews partial alpha as a cutout: use particles_blend for soft pixels")
        if fades(components):
            found.append("particles_alpha ignores tint alpha in the preview: use particles_blend to fade")
    scene, alive = Scene(recipe.particle, recipe.preview, 3), 0
    for _ in range(round(recipe.seconds / TICK)):
        scene.step()
        alive = max(alive, len(scene.particles))
        for particle in scene.particles:
            u, v, w, h = particle.rect
            if u < 0 or v < 0 or u + w > texture.width or v + h > texture.height:
                return found + [f"uv rect {particle.rect} leaves the {texture.size} texture"]
    if not alive:
        found.append("nothing was spawned")
    if alive > 400:
        found.append(f"{alive} particles alive at once")
    return found


def preview_gaps(recipe):
    effect = recipe.particle["particle_effect"]
    components = {key.removeprefix("minecraft:"): value for key, value in effect["components"].items()}
    gaps = [f"the preview does not simulate {key}" for key in sorted(set(components) - SUPPORTED)]
    if effect.get("events"):
        gaps.append("the preview does not run events")
    if "plane_normal" in components.get("emitter_shape_disc", {}):
        gaps.append("the preview keeps discs flat and ignores plane_normal")
    facing = components["particle_appearance_billboard"].get("facing_camera_mode", "lookat_xyz")
    if facing not in ("lookat_xyz", "rotate_xyz"):
        gaps.append(f"the preview draws {facing} as if it faced the camera")
    return gaps


def fades(components):
    color = components.get("particle_appearance_tinting", {}).get("color")
    stops = color["gradient"] if isinstance(color, dict) else [color or []]
    values = stops.values() if isinstance(stops, dict) else stops
    return any(isinstance(stop, list) and len(stop) == 4 and stop[3] != 1 for stop in values)


def dependencies(recipe):
    """Resolve local mcfx event targets in the same set or the approved library."""
    found = {}

    def targets(node):
        if isinstance(node, dict):
            if "particle_effect" in node:
                yield node["particle_effect"]["effect"]
            for value in node.values():
                yield from targets(value)
        elif isinstance(node, list):
            for value in node:
                yield from targets(value)

    def visit(parent, stack):
        for identifier in targets(parent.particle["particle_effect"].get("events", {})):
            if not identifier.startswith("mcfx:"):
                continue
            if identifier in stack:
                raise ValueError(f"cyclic particle event: {identifier}")
            if identifier in found:
                continue
            name = identifier.split(":")[1]
            if not name.isidentifier():
                raise ValueError(f"invalid local recipe: {identifier}")
            path = parent.path.with_name(name + ".py")
            child = Recipe(path if path.exists() else name)
            if child.particle["particle_effect"]["description"]["identifier"] != identifier:
                raise ValueError(f"wrong event target: {identifier}")
            found[identifier] = child
            visit(child, stack | {identifier})

    visit(recipe, {recipe.particle["particle_effect"]["description"]["identifier"]})
    return list(found.values())


def export(recipe, pack):
    for child in dependencies(recipe):
        write_effect(child, pack)
    paths = write_effect(recipe, pack)
    if recipe.path.resolve().parent == LIBRARY.resolve():
        notice = Path(pack) / "ParticleFX-CC0.txt"
        if not notice.exists():
            shutil.copyfile(LIBRARY / "LICENSE", notice)
    return paths


def write_effect(recipe, pack):
    texture = Path(pack) / f"{recipe.material['texture']}.png"
    particle = Path(pack) / "particles" / f"{recipe.name}.json"
    for path in (texture, particle):
        path.parent.mkdir(parents=True, exist_ok=True)
    recipe.texture.save(texture)
    particle.write_text(json.dumps(recipe.particle, indent=2) + "\n", encoding="utf-8")
    return particle, texture


def sprite_rows(frames, width=1520):
    cell = max(72, 2 * max(frames[0].size))
    count = max(1, width // (cell + 4))
    return [sprite_row(frames[start:start + count], cell) for start in range(0, len(frames), count)]


def first_run(recipe, seed):
    scene, alive = Scene(recipe.particle, recipe.preview, seed), []
    for tick in range(round(min(recipe.seconds, recipe.preview.every or recipe.seconds) / TICK)):
        scene.step()
        if scene.particles:
            alive.append(tick)
    return (alive[0], alive[-1]) if alive else (0, 1)


def render(recipe, out, panel=250, seeds=3, stills=6):
    out.mkdir(parents=True, exist_ok=True)
    scale = panel / max(recipe.preview.width, recipe.preview.height)
    sprites = frames_used(recipe.particle, recipe.texture, recipe.preview)
    rows = [label(row, f"{recipe.name}: sprites, {len(sprites)} in all") for row in sprite_rows(sprites)]
    for seed in range(1, seeds + 1):
        start, end = first_run(recipe, seed)
        frames, _ = play(recipe.particle, recipe.texture, recipe.preview, recipe.seconds, scale, every=1, seed=seed)
        row = moments(frames[start:end + 1], count=stills)
        rows.append(label(row, f"seed {seed}: {start * TICK:.2f} to {end * TICK:.2f} s, left to right"))
        if seed == 1:
            save_gif(frames[::2], out / f"{recipe.name}.gif")
    stack(rows).save(out / f"{recipe.name}.png")
    return out / f"{recipe.name}.png"


def gallery(recipes, path, columns=10, panel=160, longest=6.4):
    plays = []
    for recipe in recipes:
        scale = panel / max(recipe.preview.width, recipe.preview.height)
        preview = replace(recipe.preview, body=False)
        seconds = min(recipe.seconds, longest)
        plays.append((recipe.name, play(recipe.particle, recipe.texture, preview, seconds, scale)[0]))
    sheets = []
    for index in range(max(len(frames) for _, frames in plays)):
        sheet = Image.new("RGBA", (columns * (panel + 8), -(-len(plays) // columns) * (panel + 22)), (30, 34, 40, 255))
        for slot, (name, frames) in enumerate(plays):
            cell = label(frames[index % len(frames)], name)
            sheet.paste(cell, (slot % columns * (panel + 8) + (panel - cell.width) // 2, slot // columns * (panel + 22)))
        sheets.append(sheet)
    path.parent.mkdir(parents=True, exist_ok=True)
    save_gif(sheets, path)


def accept(recipe, annotation_file):
    """Install the checked sources together. Restore existing files if a write fails."""
    targets = {LIBRARY / recipe.path.name: recipe.path}
    if annotation_file is not None:
        targets[LIBRARY.parent / "metadata" / (recipe.name + ".json")] = annotation_file
    previous = {}
    try:
        for target, source in targets.items():
            if source.resolve() == target.resolve():
                continue
            target.parent.mkdir(exist_ok=True, parents=True)
            previous[target] = target.read_bytes() if target.exists() else None
            shutil.copyfile(source, target)
    except OSError:
        for target, data in previous.items():
            if data is None:
                target.unlink(missing_ok=True)
            else:
                target.write_bytes(data)
        raise


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    for name, text in (("render", "write <name>.png (contact sheet) and <name>.gif"),
                       ("check", "validate recipes"), ("export", "write resource pack files"),
                       ("accept", "copy approved recipes into the library")):
        command = commands.add_parser(name, help=text)
        command.add_argument("recipes", nargs="+", help="recipe .py paths, or names from the library")
        if name == "check":
            command.add_argument("--recipe-only", action="store_true", help="early draft check without metadata")
        if name in ("render", "export"):
            command.add_argument("--out", type=Path, default=Path("out" if name == "render" else "resource_pack"))
        if name == "render":
            command.add_argument("--panel", type=int, default=250, help="height or width of each still in pixels")
            command.add_argument("--seeds", type=int, default=3, help="how many random runs to show")
            command.add_argument("--stills", type=int, default=6, help="how many moments of each run to show, 2 or more")
    command = commands.add_parser("list", help="list library recipes")
    command.add_argument("--tag", help="filter by visual style")
    command = commands.add_parser("gallery", help="animate the whole library in one GIF")
    command.add_argument("--out", type=Path, default=Path("out/gallery.gif"))
    command = commands.add_parser("catalog", help="validate or build the approved reference catalog")
    command.add_argument("action", choices=("check", "build"))
    command.add_argument("--out", type=Path, default=Path("dist"))
    import feedback
    import packs
    import preview
    import search
    commands.add_parser("mcp", help="serve the ParticleFX tools on standard input and output")
    feedback.register(commands)
    packs.register(commands)
    preview.register(commands)
    search.register(commands)
    arguments = parser.parse_args()
    if arguments.command == "mcp":
        from particle_mcp import serve
        return serve()
    if arguments.command == "feedback":
        return feedback.run(arguments)
    if arguments.command == "pack":
        return packs.run(arguments)
    if getattr(arguments, "capture", False):
        return preview.run(arguments)
    if getattr(arguments, "lookup", False):
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        return search.run(arguments)
    if arguments.command == "catalog":
        from catalog import run
        return run(arguments.action, arguments.out)
    if arguments.command == "gallery":
        recipes = map(Recipe, sorted(LIBRARY.glob("*.py")))
        gallery([r for r in recipes if not getattr(r.module, "INTERNAL", False)], arguments.out)
        print(arguments.out)
        return 0
    if arguments.command == "list":
        for path in sorted(LIBRARY.glob("*.py")):
            recipe = Recipe(path)
            if getattr(recipe.module, "INTERNAL", False):
                continue
            if not arguments.tag or arguments.tag in recipe.tags:
                tags = ", ".join(recipe.tags)
                print(f"{path.stem} [{tags}]: {recipe.module.__doc__.strip().splitlines()[0]}")
        return 0
    groups = None
    if arguments.command in ("check", "accept") and not getattr(arguments, "recipe_only", False):
        from catalog import annotation, annotation_path, taxonomy
        groups = taxonomy()["groups"]
    failed = False
    for recipe in map(Recipe, arguments.recipes):
        if arguments.command == "render":
            print(render(recipe, arguments.out, arguments.panel, arguments.seeds, arguments.stills))
            continue
        if arguments.command == "export":
            print(*export(recipe, arguments.out), sep="\n")
            continue
        try:
            found = problems(recipe)
        except (MolangError, KeyError) as error:
            found = [f"{type(error).__name__}: {error}"]
        metadata_file = None
        if groups:
            try:
                if annotation(recipe, groups) is not None:
                    metadata_file = annotation_path(recipe)
            except (ValueError, OSError) as exc:
                found.append(str(exc))
        for gap in preview_gaps(recipe):
            print(f"{recipe.name}: warning: {gap}, so check it in game")
        print(f"{recipe.name}: {'ok' if not found else ''}", *found, sep="\n  " if found else "")
        failed |= bool(found)
        if arguments.command == "accept" and not found:
            accept(recipe, metadata_file)
            print(f"accepted into {LIBRARY / recipe.path.name}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
