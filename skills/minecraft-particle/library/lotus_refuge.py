"""Lotus refuge: pink petals blossom in two layers above jade leaves and close around the wearer for healing."""
from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 2.8, "height": 2.8, "floor": 0.0, "body": True}
SECONDS = 6.8
SLOTS, RATE = 40, 24

PETAL = """
......w.....
.....www....
.....wyp....
....wwypp...
...wwppypr..
...wpppyppr.
..wppppyprr.
..wpppypppr.
.wppppyppprr
.wprppyppprr
.wprppyppprr
wppprpyppprr
wppprpyppprr
wprprpyprpre
.pprrpyprpre
.prrrpyprre.
..rrrpypree.
..errpyprre.
...eeryrre..
....eeye....
.....yy.....
.....gg.....
""".split()
PINK = {"w":"fff3e4", "p":"ff96c6", "r":"e84b86", "e":"972e68", "y":"ffdf80", "g":"fe9944"}
PEACH = {"w":"fffbe4", "p":"ffc1b6", "r":"ff767b", "e":"c43964", "y":"fff199", "g":"ffae52"}
JADE = {"w":"beffae", "p":"54dba1", "r":"23a68b", "e":"116678", "y":"a5f587", "g":"399561"}
WIDTH, HEIGHT = 12, 22
FRAMES = [PINK, PEACH, JADE]


def texture():
    return strip([sprite(PETAL, colors) for colors in FRAMES], WIDTH, HEIGHT)


# Recover a shared clock and a stable slot from each particle's birth time.
UPDATE = (
    "v.birth = 3.2 - v.particle_lifetime;"
    "v.clock = v.birth + v.particle_age;"
    f"v.slot = Math.clamp(Math.floor(v.birth * {RATE} - 0.001), 0, {SLOTS - 1});"
    "v.i = Math.floor(v.slot / 2);"
    "v.layer = v.i < 6 ? 2 : (v.i < 14 ? 0 : 1);"
    "v.time = v.clock;"
    "v.fold = Math.clamp((v.clock - 2.16) * 3, 0, 1);"
    "v.hide = Math.clamp((v.clock - (v.layer == 2 ? 2.82 : 2.42)) * 2.6, 0, 1);"
    "v.grow = Math.cos(90 * v.hide) * Math.sin(90 * Math.clamp((v.time - v.i / 12) * 3.3, 0, 1));"
    "v.open = Math.cos(90 * v.fold) * Math.sin(90 * Math.clamp((v.time - 0.57 - 0.049 * v.i) * 1.95, 0, 1));"
    "v.angle = (v.layer == 0 ? v.i * 45 : v.i * 60 + 17) + 18 * v.emitter_random_1;"
    "v.bend = v.layer == 2 ? 84 : 8 + v.open * (v.layer == 0 ? 48 : 24) + 4 * Math.sin(v.i * 135 + v.time * 245);"
    "v.tilt = Math.sin(v.bend);"
    "v.length = v.grow * (v.layer == 0 ? 0.51 : (v.layer == 1 ? 0.60 : 0.51));"
    "v.radius = (v.layer == 2 ? 0.045 : (v.layer == 1 ? 0.28 : 0.33)) + v.length * Math.sin(v.bend);"
    "v.y = (v.layer == 2 ? 0.055 : 0.12) + v.length * Math.cos(v.bend);"
    "v.face = Math.mod(v.slot, 2) == 0 ? 1 : -1;"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lotus_refuge",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/lotus_refuge"},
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
                "rotation": "0",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.length * (v.layer == 2 ? 0.87 : 0.59)", "v.length"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["-v.face * Math.cos(v.bend) * Math.cos(v.angle)", "v.face * v.tilt", "-v.face * Math.cos(v.bend) * Math.sin(v.angle)"],
                },
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * len(FRAMES),
                    "uv": [0, "22 * v.layer"], "uv_size": [WIDTH, HEIGHT],
                },
            },
        },
    },
}
