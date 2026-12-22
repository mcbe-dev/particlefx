"""Ember blades: six blacksteel swords gather point down, turn and strike outwards in sequence."""
from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 2.8, "height": 2.8, "floor": 0.0, "body": True}
SECONDS = 6.8
SLOTS, RATE = 24, 24

SWORD = """
.....y.....
....yry....
.....d.....
.....m.....
.....d.....
.....m.....
.g...d...g.
.yg.mgm.gy.
..yyryryy..
...gwwwg...
....wrl....
...lwrld...
...lwrld...
...lwrld...
...lwrld...
...lwrld...
...lwrld...
...lwrld...
...lwrld...
...lwrld...
...lwrld...
....wrl....
....wrl....
....wrd....
.....r.....
""".split()
PALETTE = {"w": "fff3cc", "y": "ffbd43", "g": "a24c25", "m": "734055",
           "d": "291e38", "r": "ff4434", "l": "a21838"}
WIDTH, HEIGHT = 11, 25
FRAMES = [SWORD, [row.translate(str.maketrans("lrym", "ryww")) for row in SWORD]]
FRAMES.append(["....yyy...."] * 2 + ["....mdm...."] * 5 + ["..ggywwgg.."] * 3
              + ["....lrl...."] * 13 + [".....r....."] * 2)


def texture():
    return strip([sprite(rows, PALETTE) for rows in FRAMES], WIDTH, HEIGHT)


# Recover a shared clock and a stable slot from each particle's birth time.
UPDATE = (
    "v.birth = 3.2 - v.particle_lifetime;"
    "v.clock = v.birth + v.particle_age;"
    f"v.slot = Math.clamp(Math.floor(v.birth * {RATE} - 0.001), 0, {SLOTS - 1});"
    "v.i = Math.mod(Math.floor(v.slot / 2), 6);"
    "v.edge = v.slot >= 12;"
    "v.age = Math.max(0, v.clock - v.i / 12);"
    "v.grow = Math.sin(90 * Math.min(1, v.age * 3.5));"
    "v.strike = Math.clamp((v.clock - 2.06 - v.i * 0.106) * 2.25, 0, 1);"
    "v.turn = Math.sin(90 * Math.clamp((v.clock - 1.52 - v.i * 0.106) * 2, 0, 1));"
    "v.angle = 18 + v.i * 60 + 84 * Math.min(v.clock, 1.7) + v.emitter_random_1 * 60;"
    "v.plane = v.angle + 90 * v.turn;"
    "v.roll = 10 + 78 * v.turn;"
    "v.nx = v.edge ? Math.sin(v.plane) * Math.cos(v.roll) : Math.cos(v.plane);"
    "v.ny = v.edge ? Math.sin(v.roll) : 0;"
    "v.nz = v.edge ? -Math.cos(v.plane) * Math.cos(v.roll) : Math.sin(v.plane);"
    "v.radius = 0.80 - 0.012 * v.turn + 1.46 * v.strike * v.strike;"
    "v.scale = v.grow * (1 - v.strike * v.strike);"
    "v.y = 0.98 + 0.27 * Math.sin(180 * v.i + v.clock * 215) + 0.72 * (1 - v.grow);"
    "v.face = Math.mod(v.slot, 2) == 0 ? 1 : -1;"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ember_blades",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/ember_blades"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": SLOTS / RATE},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE * 2, "max_particles": SLOTS * 2},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.radius * Math.cos(v.angle)", "v.y",
                                      "v.radius * Math.sin(v.angle)"],
                "rotation": "v.edge ? 0 : v.face * v.roll",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["(v.edge ? 0.068 : 0.198) * v.scale", "0.45 * v.scale"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.face * v.nx", "v.face * v.ny", "v.face * v.nz"],
                },
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * len(FRAMES),
                    "uv": [0, "v.edge ? 50 : (v.turn > 0.75 && v.strike < 0.32 ? 25 : 0)"], "uv_size": [WIDTH, HEIGHT],
                },
            },
        },
    },
}
