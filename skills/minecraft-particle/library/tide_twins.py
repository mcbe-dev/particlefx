"""Tide twins: a pair of luminous koi swim up opposite sides of the player, trailing foam."""
from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 2.8, "height": 2.8, "floor": 0.0, "body": True}
SECONDS = 6.8
SLOTS, RATE = 56, 24

FISH = """
..........yy........
.........ywwy.......
.y......ywwy........
.yy...wwwwywww......
.wyy.wwrrwwwrrww....
..wwywrrowwrrrrww...
...wwyroowwrrrdwyw..
..wyywrrwwwrrrrww...
.wyy..wwyywwwwwy....
.yy....ywwyyll......
.y......lywwy.......
..........lyy.......
""".split()
WARM = {"w": "fff7d2", "y": "ffc04c", "r": "ff632e", "o": "c13932", "l": "ae5124", "d": "341733"}
COOL = {"w": "e1fffc", "y": "60fff5", "r": "259dff", "o": "3543ae", "l": "2670b3", "d": "152450"}
WIDTH, HEIGHT = 20, 12
FOAM = [".....", ".wwy.", "w..ry", "y..ry", ".yyr.", "....."]
FRAMES = [(rows, palette) for palette in (WARM, COOL) for rows in (FISH, [row[::-1] for row in FISH])]
# The tail strokes up and down. Mirror the whole fish on the reverse face.
for offset in (-1, 1):
    tail = [FISH[max(0, min(HEIGHT - 1, y + offset))][:5] + row[5:] for y, row in enumerate(FISH)]
    FRAMES += [(rows, palette) for palette in (WARM, COOL) for rows in (tail, [r[::-1] for r in tail])]
FRAMES += [(["." * 7 + row for row in ["....."] * 3 + FOAM], palette) for palette in (WARM, COOL)]
HEAD = ["...www...", "..wwrrw..", ".wwrrryw.", ".wrrrrry.", ".yrrwrry.", ".ywwwwwy.", "..yyyyy.."]
FRAMES += [(["." * 5 + row for row in [""] * 2 + HEAD], palette) for palette in (WARM, COOL)]


def texture():
    return strip([sprite(rows, palette) for rows, palette in FRAMES], WIDTH, HEIGHT)


# Recover a shared clock and a stable slot from each particle's birth time.
UPDATE = (
    "v.birth = 3.2 - v.particle_lifetime;"
    "v.clock = v.birth + v.particle_age;"
    f"v.slot = Math.clamp(Math.floor(v.birth * {RATE} - 0.001), 0, {SLOTS - 1});"
    "v.head = v.slot >= 4 && v.slot < 8;"
    "v.i = Math.floor(v.slot / 2) - (v.slot >= 4 ? 2 : 0);"
    "v.side = Math.mod(v.i, 2);"
    "v.trail = Math.floor(v.i / 2);"
    "v.swim = Math.max(0, v.clock - 0.04 * v.trail);"
    "v.angle = v.emitter_random_1 * 360 + v.side * 145 - v.swim * 231 - v.trail * 2.6;"
    "v.cut = v.angle + (v.head ? 90 : 0);"
    "v.tilt = 0.12 + 0.15 * Math.sin(330 * v.swim + v.side * 180);"
    "v.radius = 0.72 + 0.08 * Math.sin(300 * v.swim) + 0.055 * Math.sin(v.trail * 144);"
    "v.rise = 0.32 + 0.41 * v.swim + 0.27 * Math.sin(v.swim * 215 + v.side * 180);"
    "v.scale = Math.clamp((v.clock - v.i / 12) * 6, 0, 1) * Math.clamp((3.15 - v.clock) * 3, 0, 1);"
    "v.scale = v.scale * (v.trail > 0 ? 0.86 - 0.049 * v.trail : 1);"
    "v.stroke = Math.abs(Math.sin(v.swim * 920)) < 0.45 ? 0 : (Math.sin(v.swim * 920) > 0 ? 4 : 8);"
    "v.pitch = 9 + 20 * Math.cos(v.swim * 215 + v.side * 180);"
    "v.face = Math.mod(v.slot, 2) == 0 ? 1 : -1;"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:tide_twins",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/tide_twins"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": SLOTS / RATE},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE * 2, "max_particles": SLOTS * 2},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.radius * Math.cos(v.angle)", "v.rise + 0.038 * Math.sin(v.trail * 131)",
                                      "v.radius * Math.sin(v.angle)"],
                "rotation": "v.head ? 0 : v.face * v.pitch",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["(v.head ? 0.165 : 0.31) * v.scale", "(v.head ? 0.116 : 0.186) * v.scale"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.face * Math.cos(v.cut)", "v.face * (v.head ? 0 : v.tilt)", "v.face * Math.sin(v.cut)"],
                },
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * len(FRAMES),
                    "uv": [0, "12 * (v.head ? 14 + v.side : v.trail > 0 ? 12 + v.side : v.stroke + 2 * v.side + (v.face < 0 ? 1 : 0))"], "uv_size": [WIDTH, HEIGHT],
                },
            },
        },
    },
}
