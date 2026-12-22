"""Measure recipes against the vanilla particle named in their REFERENCE and draw both side by side."""
import argparse
import json
import math
import re
import statistics
import sys
from pathlib import Path

from PIL import Image

from fx import Recipe, frames_used, label, moments, save_gif, sprite_row, stack
from sim import TICK, Scene, play, shade

LIMITS = {
    "frame width": 0.0, "frame height": 0.0, "frame count": 0.35, "colors": 0.5, "palette": 9.0,
    "opaque area": 0.35, "area story": 0.10, "spawn rate": 0.25, "lifetime": 0.25, "width": 0.2, "height": 0.2,
    "rise": 0.2, "spread": 0.3, "tint red": 0.15, "tint green": 0.15, "tint blue": 0.15, "tint alpha": 0.15,
}
COPY_LIMIT = 0.85
COPY_MIN_PIXELS = 20
PANEL = 200


def load_json(path):
    text = path.read_text(encoding="utf-8-sig")
    text = re.sub(r'("(?:\\.|[^"\\])*")|//[^\n]*|/\*.*?\*/', lambda m: m[1] or "", text, flags=re.S)
    return json.loads(re.sub(r",(\s*[\]}])", r"\1", text))


def load_reference(samples, identifier):
    pack = Path(samples) / "resource_pack"
    for path in sorted((pack / "particles").glob("*.json")):
        particle = load_json(path)
        description = particle["particle_effect"]["description"]
        if description["identifier"] == identifier:
            texture = description["basic_render_parameters"]["texture"]
            return particle, Image.open(pack / f"{texture}.png").convert("RGBA")
    raise SystemExit(f"{identifier} is not in {pack}")


def lab(color):
    linear = [c / 3294.6 if c <= 10.31 else ((c / 255 + 0.055) / 1.055) ** 2.4 for c in color[:3]]
    r, g, b = linear
    xyz = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.9505, 0.2126 * r + 0.7152 * g + 0.0722 * b, \
          (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.089
    x, y, z = (t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116 for t in xyz)
    return 116 * y - 16, 500 * (x - y), 200 * (y - z)


def palette(frames):
    counts = {}
    for frame in frames:
        for count, color in frame.getcolors(1 << 20):
            if color[3] >= 26:
                counts[color[:3]] = counts.get(color[:3], 0) + count
    return counts


def palette_distance(first, second):
    def one_way(a, b):
        targets = [lab(color) for color in b]
        total = sum(a.values())
        return sum(count * min(sum((p - q) ** 2 for p, q in zip(lab(color), target)) ** 0.5 for target in targets)
                   for color, count in a.items()) / total
    return max(one_way(first, second), one_way(second, first))


def area_curve(frames, points=8):
    areas = [sum(frame.getchannel("A").tobytes()) / 255 / (frame.width * frame.height) for frame in frames]
    return [areas[round(i * (len(areas) - 1) / (points - 1))] for i in range(points)]


def pixels(image):
    return list(zip(*[iter(image.tobytes())] * 4))


def copied(first, second):
    worst = shared = total = 0.0
    for a in first:
        best = 0.0, 1
        for b in second:
            if a.size != b.size:
                continue
            pairs = [(p, q) for p, q in zip(pixels(a), pixels(b)) if p[3] or q[3]]
            same = sum(p[3] > 0 and q[3] > 0 and max(abs(m - n) for m, n in zip(p, q)) < 12 for p, q in pairs)
            if pairs:
                best = max(best, (same / len(pairs), len(pairs)))
            if len(pairs) >= COPY_MIN_PIXELS:
                worst = max(worst, same / len(pairs))
        shared, total = shared + best[0] * best[1], total + best[1]
    return max(worst, shared / max(total, 1))


def motion(particle_file, preview, count=300):
    scene, paths = Scene(particle_file, preview, 11), {}
    while len(scene.born) < count and scene.time < 400:
        scene.step()
        for particle in scene.particles:
            paths.setdefault(particle, []).append((particle.position, particle.size, particle.color, particle.age))
    alive = set(scene.particles)
    done = [path for particle, path in paths.items() if particle not in alive] or list(paths.values())

    def curve(read):
        return [statistics.fmean(read(path[0], path[round(part * (len(path) - 1))]) for path in done)
                for part in (0, 0.25, 0.5, 0.75, 1)]

    material = particle_file["particle_effect"]["description"]["basic_render_parameters"]["material"]
    tints = {f"tint {name}": (curve(lambda _, now: now[2][index]), 0.0) for index, name in enumerate(("red", "green", "blue"))}
    if material in ("particles_blend", "particles_add"):
        tints["tint alpha"] = curve(lambda _, now: now[2][3]), 0.0
    else:
        tints["tint alpha"] = [1.0] * 5, 0.0
    return tints | {
        "spawn rate": ([len(scene.born) / scene.time], 0.0),
        "lifetime": ([statistics.fmean(path[-1][3] for path in done)], 0.02),
        "width": (curve(lambda _, now: now[1][0]), 0.0),
        "height": (curve(lambda _, now: now[1][1]), 0.0),
        "rise": (curve(lambda first, now: now[0][1] - first[0][1])[1:], 0.02),
        "spread": (curve(lambda first, now: math.hypot(now[0][0] - first[0][0], now[0][2] - first[0][2]))[1:], 0.02),
    }


def tinted(particle_file, texture, preview, frames):
    scene, colors = Scene(particle_file, preview, 5), []
    for _ in range(round(4 / TICK)):
        scene.step()
        colors += [particle.color[:3] for particle in scene.particles]
    average = [statistics.fmean(channel) for channel in zip(*colors)]
    return [shade(frame, (*average, 1), "particles_blend") for frame in frames]


def measure(recipe, reference, reference_texture):
    ours = frames_used(recipe.particle, recipe.texture, recipe.preview)
    theirs = frames_used(reference, reference_texture, recipe.preview)
    ours_tinted = tinted(recipe.particle, recipe.texture, recipe.preview, ours)
    theirs_tinted = tinted(reference, reference_texture, recipe.preview, theirs)
    mine, vanilla = palette(ours_tinted), palette(theirs_tinted)
    rows = {
        "frame width": (ours[0].width, theirs[0].width, abs(ours[0].width - theirs[0].width)),
        "frame height": (ours[0].height, theirs[0].height, abs(ours[0].height - theirs[0].height)),
        "frame count": (len(ours), len(theirs), relative(len(ours), len(theirs))),
        "colors": (len(mine), len(vanilla), relative(len(mine), len(vanilla)) if abs(len(mine) - len(vanilla)) > 2 else 0),
        "palette": ("", "", palette_distance(mine, vanilla)),
    }
    areas = area_curve(ours), area_curve(theirs)
    mean_areas = [statistics.fmean(curve) for curve in areas]
    rows["opaque area"] = (*mean_areas, relative(*mean_areas))
    rows["area story"] = "", "", statistics.fmean(abs(a - b) for a, b in zip(*areas))
    moving, still = motion(recipe.particle, recipe.preview), motion(reference, recipe.preview)
    for key, (values, floor) in moving.items():
        targets = still[key][0]
        gap = statistics.fmean(abs(a - b) for a, b in zip(values, targets))
        scale = max(max(map(abs, targets)), 1e-6)
        rows[key] = values[-1], targets[-1], 0.0 if gap < floor else gap / scale
    return rows, copied(ours, theirs), ours, theirs


def relative(value, target):
    return abs(value - target) / max(abs(target), 1e-6)


def side_by_side(left, right):
    image = Image.new("RGBA", (left.width + right.width + 4, left.height), (255, 255, 255, 255))
    image.paste(left, (0, 0))
    image.paste(right, (left.width + 4, 0))
    return image


def compare(recipe, samples, out):
    reference, texture = load_reference(samples, recipe.reference)
    rows, copy, ours, theirs = measure(recipe, reference, texture)
    scale = PANEL / max(recipe.preview.width, recipe.preview.height)
    ours_play, _ = play(recipe.particle, recipe.texture, recipe.preview, recipe.seconds, scale)
    theirs_play, _ = play(reference, texture, recipe.preview, recipe.seconds, scale)
    out.mkdir(parents=True, exist_ok=True)
    stack([label(sprite_row(theirs[:16]), f"vanilla {recipe.reference}"), label(sprite_row(ours[:16]), f"recipe {recipe.name}"),
           label(moments(theirs_play), "vanilla in motion"), label(moments(ours_play), "recipe in motion")]
          ).save(out / f"{recipe.name}.png")
    pairs = [side_by_side(a, b) for a, b in zip(theirs_play, ours_play)]
    save_gif(pairs, out / f"{recipe.name}.gif")
    passed = True
    print(f"\n{recipe.name} vs {recipe.reference}")
    for key, (mine, vanilla, gap) in rows.items():
        ok = gap <= LIMITS[key]
        passed &= ok
        shown = f"{mine:8.3f} {vanilla:8.3f}" if mine != "" else " " * 17
        print(f"  {'ok  ' if ok else 'FAIL'} {key:12} {shown}  gap {gap:6.3f}  limit {LIMITS[key]}")
    ok = copy <= COPY_LIMIT
    print(f"  {'ok  ' if ok else 'FAIL'} not a copy   identical pixels {copy:.2f}  limit {COPY_LIMIT}")
    return passed and ok, pairs


def board(results, path, columns=4):
    total = max(len(pairs) for _, pairs in results)
    cell_w = max(pairs[0].width for _, pairs in results)
    cell_h = max(pairs[0].height for _, pairs in results) + 14
    frames = []
    for index in range(total):
        sheet = Image.new("RGBA", (columns * (cell_w + 8), -(-len(results) // columns) * (cell_h + 8)), (30, 34, 40, 255))
        for slot, (name, pairs) in enumerate(results):
            cell = label(pairs[index % len(pairs)], f"{name}: vanilla | recipe")
            sheet.paste(cell, (slot % columns * (cell_w + 8), slot // columns * (cell_h + 8)))
        frames.append(sheet)
    save_gif(frames, path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recipes", nargs="+")
    parser.add_argument("--samples", required=True, help="checkout of Mojang/bedrock-samples")
    parser.add_argument("--out", type=Path, default=Path("out/compare"))
    arguments = parser.parse_args()
    results, failed = [], []
    for recipe in map(Recipe, arguments.recipes):
        ok, pairs = compare(recipe, arguments.samples, arguments.out)
        results.append((recipe.name, pairs))
        failed += [] if ok else [recipe.name]
    board(results, arguments.out / "board.gif")
    print(f"\n{len(results) - len(failed)}/{len(results)} within limits", *failed)
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())
