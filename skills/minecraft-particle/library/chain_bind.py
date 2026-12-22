"""Chain bind: an iron chain that winds up a body, cinches tight, squeezes twice and bursts: boss snares, roots, stuns."""
from pixels import sprite, strip

PREVIEW = {"every": 3.0, "width": 2.6, "height": 2.6, "floor": 0.0, "body": True}
SECONDS = 6.0

LINK = """
..lwwwl.......
.lw...lm......
wl....lwwwwllm
lm....mmmmmddd
.mm...md......
..mdddd.......
""".split()
GLINT = """
..wwwww.......
.ww...wl......
ww....wwwwwwwl
wl....lllllmmm
.ll...lm......
..lmmmm.......
""".split()
STORY = [LINK, LINK, LINK, GLINT, LINK, LINK, LINK, LINK]
WIDTH, HEIGHT = len(LINK[0]), len(LINK)
PALETTE = {"w": "eef2f8", "l": "b3bccb", "m": "747e92", "d": "3f465a"}

LINKS = 22
RATE = 30
TOTAL = 2.7
BREAK = 2.2
PIXEL = 0.032
SPACING = 11 * PIXEL
RADII = [0.95, 0.93, 0.91, 0.89, 0.87, 0.85, 0.83, 0.8, 0.42, 0.52, 0.5, 0.5, 0.5, 0.42,
         0.48, 0.48, 0.48, 0.48, 0.4, 0.46, 0.46, 0.46, 0.46, 0.64, 0.76, 0.85, 0.91, 0.94]

CLOCK = f"({TOTAL} - variable.particle_lifetime + variable.particle_age)"
INDEX = f"Math.floor(({TOTAL} - variable.particle_lifetime) * {RATE} + 0.01)"
LOOSE = f"Math.max(0, {CLOCK} - {BREAK})"
WOUND = f"({CLOCK} < {BREAK} ? variable.radius : 0.46)"
ANGLE = (f"(variable.emitter_random_1 * 360 + ({INDEX} - {LINKS / 2}) * {SPACING} / {WOUND} * 57.3"
         f" + Math.min({CLOCK}, 1) * 120)")
RISE = f"(0.3 + {INDEX} * 0.048)"
FALL = f"{LOOSE} * (1.2 * variable.particle_random_2 + 0.4) - {LOOSE} * {LOOSE} * 7"
SCALE = f"Math.min(1, 0.4 + variable.particle_age * 9) * (1 - {LOOSE} * 1.3)"


def texture():
    return strip([sprite(rows, PALETTE) for rows in STORY], WIDTH, HEIGHT)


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
            "minecraft:emitter_lifetime_once": {"active_time": round((LINKS + 0.5) / RATE, 3)},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE, "max_particles": LINKS},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": f"{TOTAL} - variable.emitter_age"},
            "minecraft:particle_motion_parametric": {
                "relative_position": [f"Math.cos({ANGLE}) * variable.radius",
                                      f"Math.max(0.06, {RISE} + {FALL})",
                                      f"Math.sin({ANGLE}) * variable.radius"],
                "rotation": f"{LOOSE} * (variable.particle_random_3 - 0.5) * 1400"},
            "minecraft:particle_appearance_billboard": {
                "size": [f"{WIDTH * PIXEL / 2} * {SCALE}", f"{HEIGHT * PIXEL / 2} * {SCALE}"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * len(STORY),
                    "flipbook": {"base_UV": [0, 0], "size_UV": [WIDTH, HEIGHT], "step_UV": [0, HEIGHT],
                                 "frames_per_second": 9, "max_frame": len(STORY), "loop": True},
                },
            },
            "minecraft:particle_appearance_lighting": {},
        },
    },
}
