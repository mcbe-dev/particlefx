"""Soul convoy: three flickering little spirits spiral up, pause and scatter in a shower of sparks."""
from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 2.8, "height": 2.8, "floor": 0.0, "body": True}
SECONDS = 6.8
SLOTS, RATE = 33, 24

GHOST = """
......c.....
.....cc..l..
..l..cw.cl..
..clcwwcll..
.lccwwwwccl.
.lwwwwwwwcl.
lcwddwwddwcl
lcwddwwddwcl
lcwwwwwwwwcl
.lcwwddwwcl.
.lccwwwwcll.
..llcwwcll..
...blccbl...
....blb.....
""".split()
PALETTE = {"w": "e1fff4", "c": "50ffda", "l": "14c2c5", "b": "2864a9", "d": "161b42"}
WIDTH, HEIGHT = 12, 14
FLAME = ["....c.......", "..l.cc...l..", "..c.cwc.cl..", "..llcwwccl.."] + GHOST[4:]
BLINK = GHOST[:6] + ["lcwwwwwwwwcl", "lcwddwwddwcl"] + GHOST[8:]
SPARK = ["............"] * 4 + [".....c......", "....cwc.....", "...cwwwc....", "....cwc.....", ".....l......"]
FRAMES = [GHOST, FLAME, BLINK, SPARK]


def texture():
    return strip([sprite(rows, PALETTE) for rows in FRAMES], WIDTH, HEIGHT)


# Recover a shared clock and a stable slot from each particle's birth time.
UPDATE = (
    "v.birth = 3.2 - v.particle_lifetime;"
    "v.clock = v.birth + v.particle_age;"
    f"v.slot = Math.clamp(Math.floor(v.birth * {RATE} - 0.001), 0, {SLOTS - 1});"
    "v.i = Math.mod(v.slot, 3);"
    "v.tail = Math.floor(v.slot / 3);"
    "v.t = Math.max(0, v.clock - v.tail * 0.05);"
    "v.rise = Math.sin(90 * Math.min(1, v.t * 0.65));"
    "v.out = Math.clamp((v.t - 2.2) * 1.8, 0, 1);"
    "v.angle = v.i * 120 + 167 * v.rise + 119 * v.t + 20 * v.emitter_random_1;"
    "v.radius = 0.57 + 0.18 * v.rise + 0.11 * Math.sin(v.t * 250 + v.i * 120) + v.out * 0.37;"
    "v.y = 0.16 + v.rise * (0.62 + 0.32 * v.i) + 0.11 * Math.sin(v.t * 410 + v.i * 60) + v.out * 0.51;"
    "v.size = Math.min(1, v.particle_age * 6) * (1 - v.out) * (v.tail == 0 ? 1 : 0.84 - 0.065 * v.tail);"
    "v.wiggle = 0.025 * Math.sin(v.tail * 79 + v.clock * 360);"
    "v.frame = Math.mod(Math.floor(v.clock * 9 + v.i), 2);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:soul_convoy",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/soul_convoy"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": SLOTS / RATE},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE * 2, "max_particles": SLOTS * 2},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.radius * Math.cos(v.angle)", "v.y - 0.029 * v.tail + v.wiggle",
                                      "v.radius * Math.sin(v.angle)"],
                "rotation": "16 * Math.sin(v.t * 330 + v.i * 100)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["0.165 * v.size", "0.193 * v.size"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * len(FRAMES),
                    "uv": [0, "14 * (v.tail > 0 ? 3 : (Math.mod(v.t + 0.5 * v.i, 1.4) < 0.11 ? 2 : v.frame))"], "uv_size": [WIDTH, HEIGHT],
                },
            },
        },
    },
}
