"""Seraph mantle: two fans of gilded feathers fold around the wearer and open again for a rescue or revival."""
from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 2.8, "height": 2.8, "floor": 0.0, "body": True}
SECONDS = 6.8
SLOTS, RATE = 32, 28

FEATHER = """
.........w.
........ww.
.......wyw.
......wwwc.
.....wwwlc.
....wwwllc.
...wwwllcc.
..wwwylccc.
..wwwylcc..
.wwwyyccc..
.wwwyccccb.
.wwyycccb..
.wwylcccb..
.wwylccb...
.wyylcc....
.wwylccb...
..wycccb...
..wyccb....
..wycb.....
...yg......
...yg......
....g......
""".split()
PALETTE = {"w": "fffde8", "y": "ffdc70", "g": "c77b38", "l": "d4eeff", "c": "96badf", "b": "546799"}
WIDTH, HEIGHT = 11, 22
FRAMES = [FEATHER, [row[::-1] for row in FEATHER]]


def texture():
    return strip([sprite(rows, PALETTE) for rows in FRAMES], WIDTH, HEIGHT)


# Recover a shared clock and a stable slot from each particle's birth time.
UPDATE = (
    "v.birth = 3.2 - v.particle_lifetime;"
    "v.clock = v.birth + v.particle_age;"
    f"v.slot = Math.clamp(Math.floor(v.birth * {RATE} - 0.001), 0, {SLOTS - 1});"
    "v.i = Math.floor(v.slot / 2);"
    "v.side = Math.mod(v.i, 2) == 0 ? 1 : -1;"
    "v.p = Math.floor(v.i / 2) / 7;"
    "v.time = Math.min(v.clock, (3.2 - v.clock) * 1.45);"
    "v.scale = Math.sin(90 * Math.clamp((v.time - 1.08 * v.p) * 4, 0, 1));"
    "v.fold = Math.sin(90 * Math.clamp((v.time - 1.31) * 2.1, 0, 1));"
    "v.angle = -90 + v.side * (10 + v.p * (72 + 78 * v.fold));"
    "v.radius = 0.44 + 0.57 * v.p - 0.37 * v.fold * v.p;"
    "v.plane = v.angle - v.side * v.p * 67 * (1 - v.fold);"
    "v.tilt = 0.28 + 0.12 * v.fold;"
    "v.lift = 0.72 + 0.65 * v.p + 0.06 * Math.sin(v.clock * 230 - 140 * v.p);"
    "v.length = 0.29 + 0.23 * v.p + 0.11 * Math.sin(180 * v.p);"
    "v.face = Math.mod(v.slot, 2) == 0 ? 1 : -1;"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:seraph_mantle",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/seraph_mantle"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": SLOTS / RATE},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE * 2, "max_particles": SLOTS * 2},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.radius * Math.cos(v.angle)", "v.lift - v.fold * v.p * 0.29",
                                      "v.radius * Math.sin(v.angle)"],
                "rotation": "v.face * v.side * (10 + 6 * v.p - v.fold * 50)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.length * 0.50 * v.scale", "v.length * v.scale"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.face * Math.cos(v.plane)", "v.face * v.tilt", "v.face * Math.sin(v.plane)"],
                },
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * len(FRAMES),
                    "uv": [0, "v.face * v.side > 0 ? 22 : 0"], "uv_size": [WIDTH, HEIGHT],
                },
            },
        },
    },
}
