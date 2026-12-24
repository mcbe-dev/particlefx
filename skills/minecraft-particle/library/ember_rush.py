"""A front of fire races forward from the caster. Spawn at the feet and set variable.yaw."""
from pixels import sprite, strip

TECHNIQUE = "ground"
PREVIEW = {"focus_z": 2.4, "every": 1.6, "width": 4.15, "height": 4.15, "floor": 0}
SECONDS = 4.80

COUNT = 8
PALETTE = {"w": "fffdd6", "y": "ffda51", "o": "ff8f1f", "r": "e64619", "d": "933323",
           "m": "634249", "s": "463741", "a": "956452"}
FLAMES = [
    ["", "...y....", "..ywy...", ".ywwwy..", "yywwwyo.", ".oyyyo..", "..ooo..."],
    ["....o...", "...oy.o.", "..oyy.o.", ".oyyyyo.", ".oywwyy.", "roywwyyo", ".royyoo.", "..rrro.."],
    ["..r.....", "..or..o.", ".roy..o.", ".oyyo.or", "rooyyoor", "royyyyo.", ".rooyor.", "..rrdr.."],
    ["....r...", "...ro...", ".o.or...", ".ooorr..", ".rooodr.", "drroord.", ".ddrrd.."],
    ["...m....", ".mmma...", ".maamm..", "maamrmm.", ".mmmsms.", "..mss..."],
    ["..m..m..", ".amm.mm.", ".mm..sm.", "ms..ms..", ".mss...."],
    ["..m..s..", "......m.", ".s..m...", "...s...."],
    ["", "", "...y....", "...w....", "...o...."],
]


def texture():
    return strip([sprite(rows, PALETTE) for rows in FLAMES], 8, 8)


# Use the midpoint of the dash as the emitter. Heading is in degrees from +X toward +Z.
UPDATE = (
    "v.heading = v.bearing??(90+(v.yaw??0));"
    "v.dist = (v.linked??0)?v.particle_random_1*v.distance:1.65+v.particle_random_1*3;"
    "v.age = v.particle_age - 0.43 * v.particle_random_1;"
    "v.t = Math.clamp(v.age / (0.56 + 0.32 * v.particle_random_3), 0, 1);"
    "v.spark = v.particle_random_2 < 0.34;"
    "v.along = v.dist + 0.23 * v.t;"
    "v.across = (v.particle_random_4 - 0.5) * (0.42 + v.t * 0.94);"
    "v.y = v.spark ? 0.12 + (2.1 + 4.1 * v.particle_random_4) * v.t * (1 - v.t) : 0.16 + (0.46 + v.particle_random_3 * 0.9) * v.t;"
    "v.s = (v.spark ? 0.15 : 0.15 + 0.18 * v.particle_random_2) * Math.clamp(Math.min(v.t * 8, (1 - v.t) * 4), 0, 1);"
    "v.frame = v.spark ? 7 : Math.min(6, Math.floor(v.t * 7));"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ember_rush",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/ember_rush"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.1},
            "minecraft:emitter_rate_instant": {"num_particles": 46},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.32"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.along * Math.cos(v.heading) - v.across * Math.sin(v.heading)", "v.y+(v.dy??0)*v.particle_random_1", "v.along * Math.sin(v.heading) + v.across * Math.cos(v.heading)"],
                "rotation": "v.spark ? 30 + 180 * v.t : 9 * Math.sin(v.t * 420)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s * (v.spark ? 1 : 1.26)"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 8 * COUNT,
                    "uv": [0, "8 * (v.frame)"], "uv_size": [8, 8],
                },
            },
        },
    },
}
