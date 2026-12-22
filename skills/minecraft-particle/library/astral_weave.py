"""Astral weave: a crescent and a sun draw interlocking gold and violet paths around the caster."""
from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 2.8, "height": 2.8, "floor": 0.0, "body": True}
SECONDS = 6.8
SLOTS, RATE = 54, 24

MOON = """
.....lll....
...llwwl....
..lwwl......
.lwwl.......
.lwcl.......
lwwcl.......
lwwcl......l
.lwcc....cl.
.lwwccclll..
..lwwwwcl...
...lllll....
............
""".split()
SUN = """
.....yy.....
..y..ww..y..
...ygwwgy...
..ygwwwwgy..
..gwwyywwg..
yywwyyyywwyy
yywwyyyywwyy
..gwwyywwg..
..ygwwwwgy..
...ygwwgy...
..y..ww..y..
.....yy.....
""".split()
WIDTH = HEIGHT = 12
PALETTE = {"l": "9254ff", "w": "fff9e8", "c": "d8adff", "y": "ffcd49", "g": "ff8824"}
STAR = ["............"] * 3 + [".....l......", ".....c......", "...lcwcl....", ".....c......", ".....l......"]
FRAMES = [MOON, SUN, STAR, [row.translate(str.maketrans("lc", "gy")) for row in STAR]]


def texture():
    return strip([sprite(rows, PALETTE) for rows in FRAMES], WIDTH, HEIGHT)


# Recover a shared clock and a stable slot from each particle's birth time.
UPDATE = (
    "v.birth = 3.2 - v.particle_lifetime;"
    "v.clock = v.birth + v.particle_age;"
    f"v.slot = Math.clamp(Math.floor(v.birth * {RATE} - 0.001), 0, {SLOTS - 1});"
    "v.side = Math.mod(v.slot, 2);"
    "v.tail = Math.floor(v.slot / 2);"
    "v.angle = (v.clock * 202 - v.tail * 9.2 + 35 * v.emitter_random_1) * (1 - 2 * v.side) + v.side * 86;"
    "v.launch = Math.sin(90 * Math.min(1, v.clock * 2.6));"
    "v.out = Math.clamp((v.clock - 2.31 - 0.012 * v.tail) * 1.9, 0, 1);"
    "v.radius = (0.95 * v.launch + 0.15 * v.out);"
    "v.slope = (1 - v.side * 2) * 0.82;"
    "v.scale = Math.min(1, v.particle_age * 9) * (1 - v.out) * (v.tail == 0 ? 1 : 0.68 - 0.020 * v.tail);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:astral_weave",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/astral_weave"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": SLOTS / RATE},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE * 2, "max_particles": SLOTS * 2},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["0.572 * v.radius * Math.cos(v.angle)", "0.94 + v.slope * v.radius * Math.cos(v.angle)",
                                      "v.radius * Math.sin(v.angle)"],
                "rotation": "v.side == 0 ? 18 * Math.sin(v.clock * 180) : v.clock * 74",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["0.19 * v.scale", "0.19 * v.scale"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * len(FRAMES),
                    "uv": [0, "12 * (v.side + (v.tail > 0 ? 2 : 0))"], "uv_size": [WIDTH, HEIGHT],
                },
            },
        },
    },
}
