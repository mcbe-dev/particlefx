"""Interpret sampled WebGL evidence. Only technical failures block the command."""
from fx import problems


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
    return dict(errors=errors, warnings=warnings, visible_samples=len(visible),
                sample_count=len(frames), slow_fps=slow["settings"]["fps"],
                slow_visible_samples=slow_seen, peak_sprites=max(s["particles"] for s in frames))
