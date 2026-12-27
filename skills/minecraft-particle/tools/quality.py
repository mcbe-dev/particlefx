"""Interpret sampled WebGL evidence. Only technical failures block the command."""
import copy
from PIL import Image
from fx import LIBRARY, Recipe, problems


def assess(recipe, report, slow):
    track = report["tracks"][0]
    frames = track["samples"]
    size = report["settings"]["size"]
    warnings = []
    errors = problems(recipe)
    if any(s.get("invalid") for s in frames + slow["tracks"][0]["samples"]):
        errors.append("Non-finite particle data or a sampled UV rectangle outside the texture atlas")

    def warn(kind, message, view=None, samples=()):
        warnings.append(dict(code=kind, message=message, view=view,
                             times=[round(s["time"], 4) for s in samples]))

    yaw = [s for s in frames if s.get("yawMismatch")]
    if yaw:
        warn("yaw", "A 90 degree yaw did not rotate every center around the emitter. Check fixed world elements.",
             samples=yaw)
    visible = [s for s in frames if any(v["pixels"] for v in s["views"].values())]
    if not visible:
        warn("not_seen", "No sampled camera saw a change. Check the timing, zoom and emitter location.")
    elif len(visible) == 1 and len(frames) >= 6:
        warn("brief", "Only one sample was visible. Inspect the adjacent times.", samples=visible)
    for name in report["settings"]["views"]:
        seen = [s for s in frames if s["views"][name]["pixels"]]
        if visible and not seen:
            warn("empty_view", "Visible in other views only. Check facing and field of view.", name)
        covered, clipped, jumps = [], [], []
        previous = None
        for frame in frames:
            view = frame["views"][name]
            if view["unobstructed"] >= 12 and view["pixels"] < view["unobstructed"] * .15:
                covered.append(frame)
            box = view["box"]
            if box:
                x, y, right, bottom = box
                if min(x, y) == 0 or max(right, bottom) == size - 1:
                    clipped.append(frame)
                center = ((x + right) / 2, (y + bottom) / 2)
                if previous and max(abs(a - b) for a, b in zip(center, previous)) > size * .45:
                    jumps.append(frame)
                previous = center
            else:
                previous = None
        if covered:
            warn("occluded", "The reference model hides over 85% of changed pixels.", name, covered)
        if clipped:
            warn("edge", "The visible effect touches a frame edge. Check intentional cropping.", name, clipped)
        if jumps:
            warn("jump", "The visible center shifted over 45% of the frame between samples.", name, jumps)

    slower = slow["tracks"][0]["samples"]
    slow_seen = sum(any(v["pixels"] for v in s["views"].values()) for s in slower)
    if visible and slow_seen < len(visible) * .6:
        warn("low_fps", "Fewer than 60% as many samples were visible at the slower frame rate.")
    metrics = signals(frames, size, report["settings"]["views"])
    warnings.extend(metrics["alerts"])
    matches = neighbors(recipe) if recipe else []
    if matches:
        warn("similar", "Review shared artwork or movement with " + ", ".join(m["id"] for m in matches))
    return dict(errors=errors, warnings=warnings, visible_samples=len(visible),
                related=matches, peak_coverage=metrics["peak_coverage"],
                sample_count=len(frames), slow_fps=slow["settings"]["fps"],
                slow_visible_samples=slow_seen, peak_sprites=max(s["particles"] for s in frames))


def signals(samples, size, views):
    """Advisory thresholds. Retain the timestamp and camera for human inspection."""
    warnings = []
    def warn(code, message, affected, view=None):
        if affected:
            warnings.append(dict(code=code, message=message, view=view,
                                 times=[round(s["time"], 4) for s in affected]))

    peak = max(s["particles"] for s in samples)
    warn("density", "At least 250 live sprites. Profile concurrent casts on the target device.",
         [s for s in samples if s["particles"] >= 250])
    warn("blank_uv", "One or more sampled sprite rectangles contain no opaque or translucent pixels.",
         [s for s in samples if s.get("blankUV")])
    coverage = {}
    for view in views:
        def area(s):
            return s["views"][view]["pixels"] / (size * size)
        peak_area = max(map(area, samples))
        coverage[view] = round(peak_area, 6)
        if 0 < peak_area < .0008:
            warn("tiny", "Peak coverage below 0.08%. Check the intended scale.", [max(samples, key=area)], view)
        warn("overdraw", "The effect covers at least half of the frame.",
             [s for s in samples if area(s) >= .5], view)
        if view == "first":
            warn("crosshair", "At least 40% of the center region changes in first person.",
                 [s for s in samples if s["views"][view].get("centerCoverage", 0) >= .4], view)
        if len(samples) >= 6:
            visible = [i for i, s in enumerate(samples) if area(s)]
            if visible and visible[0] >= len(samples)/3:
                warn("lead_in", "The first third of the sampled window is empty.", [samples[visible[0]]], view)
            warn("cutoff", "A large area vanishes between adjacent samples. Check the last visible frame.",
                 [b for a,b in zip(samples,samples[1:]) if b["time"]-a["time"] <= .25
                  and area(a) > .02 and area(b) < area(a)*.03], view)
    return dict(peak_sprites=peak, peak_coverage=coverage, alerts=warnings)


def signature(recipe):
    """Compare the alpha silhouette and animation components independently of the palette."""
    image = recipe.texture.convert("RGBA")
    alpha = image.getchannel("A").resize((16, 16), Image.Resampling.BOX)
    mask = int.from_bytes(alpha.point(lambda a: 255 if a > 24 else 0).convert("1").tobytes(), "big")
    parts = recipe.particle["particle_effect"]["components"]
    movement = {k: v for k, v in parts.items() if "motion" in k or "emitter_shape" in k
                or "initial_speed" in k or "initialization" in k}
    return mask, movement, image.size, image.tobytes()


def neighbors(recipe):
    mask, motion, size, pixels = signature(recipe)
    hits = []
    for path in sorted(LIBRARY.glob("*.py")):
        if path.resolve() == recipe.path.resolve():
            continue
        other = Recipe(path)
        if getattr(other.module, "INTERNAL", False):
            continue
        candidate, movement, dimensions, texture = signature(other)
        same_texture = size == dimensions and pixels == texture
        overlap = (mask & candidate).bit_count() / max(1, (mask | candidate).bit_count())
        same_motion = bool(motion) and motion == movement
        if same_texture or (same_motion and overlap >= .90):
            hits.append(dict(id=other.name, same_texture=same_texture, same_motion=same_motion,
                             silhouette=round(overlap, 3)))
    return sorted(hits, key=lambda r: (r["same_texture"], r["same_motion"], r["silhouette"]), reverse=True)[:5]


def repair(recipe):
    """Correct only declarations derivable from this input. Preserve the author's source."""
    result = copy.copy(recipe)
    result.particle = copy.deepcopy(recipe.particle)
    face = result.particle["particle_effect"]["components"]["minecraft:particle_appearance_billboard"]
    changes = []
    uv = face.get("uv")
    if uv and (uv.get("texture_width"), uv.get("texture_height")) != recipe.texture.size:
        uv.update(texture_width=recipe.texture.width, texture_height=recipe.texture.height)
        changes.append("Match UV texture dimensions to the supplied PNG")
    direction = face.get("direction", {})
    vector = direction.get("custom_direction")
    if direction.get("mode") == "custom_direction" and isinstance(vector, (list, tuple)) and len(vector) == 3:
        direction["mode"] = "custom"
        changes.append("Use custom mode for the three-component direction vector")
    return result, changes
