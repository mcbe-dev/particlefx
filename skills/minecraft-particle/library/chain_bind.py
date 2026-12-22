"""Chain bind: an iron chain that winds up a body, cinches tight, squeezes twice and bursts: boss snares, roots, stuns."""
import math

from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 2.6, "height": 2.6, "floor": 0.0, "body": True}
SECONDS = 6.8

LINK = """
.....llllll.....
....lwwwwwlm....
..lwml....llmd..
llwwwm....mllwll
mmdmmd....mdmdmm
..lmml....lmmd..
....mmmmmmdd....
.....dddddd.....
""".split()
GLINT = [row.translate(str.maketrans("dml", "mlw")) for row in LINK]
STORY = [LINK, LINK, LINK, GLINT, LINK, LINK, LINK, LINK]
WIDTH, HEIGHT = len(LINK[0]), len(LINK)
PALETTE = {"w": "eef2f8", "l": "b3bccb", "m": "747e92", "d": "3f465a"}

LINKS = 19
RATE = 29
TOTAL = 3.2
BREAK = 2.7
PIXEL = 0.030
SPACING = 0.406
# One node every 100 ms. Tighten twice and hold before the links scatter.
RADII = ([0.80, 0.78, 0.76, 0.74, 0.72, 0.7, 0.68, 0.66, 0.64, 0.62, 0.6, 0.58]
         + [0.56] * 4 + [0.52, 0.50, 0.54] + [0.55] * 2
         + [0.51, 0.50, 0.54, 0.54, 0.54, 0.54, 0.54, 0.66, 0.76, 0.84, 0.9, 0.93])

CLOCK = f"({TOTAL} - variable.particle_lifetime + variable.particle_age)"
# Sample each face twice to reduce skipped slots. Bias exact frame boundaries into the preceding slot.
SLOT = f"Math.min({4 * LINKS - 1}, Math.floor(({TOTAL} - variable.particle_lifetime) * {RATE} - 0.001))"
# Wrap with both faces first. Add the narrow edges on a second pass during the hold.
INDEX = f"Math.mod(Math.floor({SLOT} / 2), {LINKS})"
BACK = f"(Math.mod({SLOT}, 2) > 0)"
LOOSE = f"Math.max(0, {CLOCK} - {BREAK})"
WOUND = f"({CLOCK} < {BREAK} ? variable.radius : 0.54)"
ANGLE = (f"(variable.emitter_random_1 * 360 + ({INDEX} - {LINKS / 2}) * {SPACING} / {WOUND} * 57.3"
         f" + Math.min({CLOCK}, 1) * 120)")
BASE = 0.10
RISE_STEP = (1.8 - 2 * BASE) / (LINKS - 1)
SLOPE = RISE_STEP / SPACING
# The narrow edge crosses the ring at 90 degrees. Both planes follow the helix tangent.
PITCH = math.radians(45)
OFFSET = math.degrees(math.asin(SLOPE * math.tan(PITCH)))
EDGE = f"({SLOT} >= {LINKS * 2})"
TWIST = f"(Math.mod({INDEX}, 2) > 0 ? 1 : -1) * ({EDGE} ? -1 : 1)"
NORMAL = f"({ANGLE} - {TWIST} * {OFFSET} + ({BACK} ? 180 : 0))"
RADIAL = math.cos(PITCH)
VERTICAL = f"{TWIST} * ({BACK} ? {-math.sin(PITCH)} : {math.sin(PITCH)})"
TILT = math.degrees(math.asin(math.sin(math.atan(SLOPE)) / RADIAL))
ROLL = f"({BACK} ? {TILT} : {-TILT})"
RISE = f"({BASE} + {INDEX} * {RISE_STEP})"
FALL = f"{LOOSE} * (1.2 * Math.sin({INDEX} * 431) + 0.8) - {LOOSE} * {LOOSE} * 7"
SCALE = f"Math.clamp(({CLOCK} - {INDEX} * 2 / {RATE}) * 14, 0, 1) * (1 - {LOOSE} * 1.3)"


def variants(row):
    return row + ".." + row[2:] + row[:-2] + ".."


def texture():
    frames = []
    for rows in STORY:
        edge = ["llmlll....lllmll"] * 3 + ["mmldmm....mmdlmm"] * 3 + ["ddmddd....dddmdd"] * 2
        combined = [variants(face) + variants(side) for face, side in zip(rows, edge)]
        frames.append(sprite(combined, PALETTE))
    return strip(frames, 6 * WIDTH, HEIGHT)


# The back of a link has a reversed horizontal texture axis.
END = f"({INDEX} == 0 ? ({BACK} ? 1 : 2) : ({INDEX} == {LINKS - 1} ? ({BACK} ? 2 : 1) : 0))"


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:chain_bind",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/chain_bind"},
        },
        "curves": {
            "variable.radius": {"type": "linear", "input": CLOCK, "horizontal_range": TOTAL, "nodes": RADII},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 4 * LINKS / RATE},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE * 2, "max_particles": LINKS * 8},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": f"{TOTAL} - variable.emitter_age"},
            "minecraft:particle_motion_parametric": {
                "relative_position": [f"Math.cos({ANGLE}) * variable.radius",
                                      f"Math.max(0.06, {RISE} + {FALL})",
                                      f"Math.sin({ANGLE}) * variable.radius"],
                "rotation": f"{ROLL} + {LOOSE} * Math.cos({INDEX} * 123) * 700"},
            "minecraft:particle_appearance_billboard": {
                "size": [f"{WIDTH * PIXEL / 2} * {SCALE}", f"{HEIGHT * PIXEL / 2} * {SCALE} * ({EDGE} ? 0.25 : 1)"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": [f"{RADIAL} * Math.cos({NORMAL})", VERTICAL,
                                         f"{RADIAL} * Math.sin({NORMAL})"],
                },
                "uv": {
                    "texture_width": 6 * WIDTH, "texture_height": HEIGHT * len(STORY),
                    "flipbook": {"base_UV": [f"{WIDTH} * ({END} + ({EDGE} ? 3 : 0))", 0], "size_UV": [WIDTH, HEIGHT], "step_UV": [0, HEIGHT],
                                 "frames_per_second": 9, "max_frame": len(STORY), "loop": True},
                },
            },
            "minecraft:particle_appearance_lighting": {},
        },
    },
}
