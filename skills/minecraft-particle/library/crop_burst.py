"""Harvest: golden ears, loose grain and torn green leaves scatter from a ripe crop."""
from pixels import sprite, strip

PREVIEW = {"every": 1.3, "width": 2.4, "height": 2.4, "floor": 0.0}
SECONDS = 3.90

COUNT = 4
PALETTE = {"w": "fff398", "y": "f6c246", "b": "ba7124", "l": "b3e653", "g": "69aa32", "d": "377432"}


def texture():
    ear = ["...w....", ".w.y.w..", ".yybyy..", "..byb...", ".wybyy..", "..byb...", "...g....", "...d...."]
    leaf = ["........", ".....ll.", "...lllg.", "..llggd.", ".lggdd..", ".gdd....", "d......."]
    grain = ["........", "........", "....w...", "...wy...", "...yb...", "...b...."]
    husk = ["........", "........", "..l.....", "...lg...", "....gg..", ".....d.."]
    return strip([sprite(rows, PALETTE) for rows in (ear, leaf, grain, husk)], 8, 8)


UPDATE = (
    "v.t = v.particle_age / v.particle_lifetime;"
    "v.a = v.particle_random_1 * 360;"
    "v.frame = Math.floor(v.particle_random_2 * 4);"
    "v.leaf = v.frame == 1 || v.frame == 3;"
    "v.r = (0.48 + 0.5 * v.particle_random_3) * Math.sin(90 * v.t);"
    "v.y = 0.09 + 0.19 * (1 - v.t) + (1.86 + 2.88 * v.particle_random_4) * v.t * (1 - v.t);"
    "v.s = (0.105 + v.particle_random_3 * 0.07) * Math.clamp(Math.min(v.t * 9, (1 - v.t) * 5), 0, 1);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crop_burst",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/crop_burst"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.1},
            "minecraft:emitter_rate_instant": {"num_particles": 16},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "0.64 + 0.36 * v.particle_random_3"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r * Math.cos(v.a)", "v.y", "v.r * Math.sin(v.a)"],
                "rotation": "v.leaf ? 60 * Math.sin(v.a + v.t * 480) : 50 * Math.cos(v.a) + (v.particle_random_3 - 0.5) * v.t * 400",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 8 * COUNT,
                    "uv": [0, "8 * v.frame"], "uv_size": [8, 8],
                },
            },
        },
    },
}
