"""Blink departure: violet smoke folds into a dark seam and snaps into rising cinders."""
from pixels import sprite, strip

PREVIEW = {"every": 1.3, "width": 2.85, "height": 2.85, "floor": 0}
SECONDS = 3.90

COUNT = 6
PALETTE = {"w": "fff1ff", "p": "eb9bff", "m": "be59ed", "v": "7334ad", "b": "432067", "d": "241633"}
ART = [
    ["....v...", ".vb.bbv.", ".b..db..", "vb...db.", ".bd.db..", "..dbb..."],
    ["...vv...", "..vbbb..", ".vbbddb.", "vbbddddb", "bbdddddb", ".bddddb.", "..bbdb.."],
    ["..p.....", "...m....", "...p....", "...w....", "...p....", "....m..."],
    ["...p....", "...w....", "..pwp...", "..pwp...", "..pwp...", "..pwp...", "...w....", "...p...."],
    ["", "", "...p....", "..pwp...", "...p...."],
    ["", "", "", "...m....", "...v...."],
]


def texture():
    return strip([sprite(rows, PALETTE) for rows in ART], 8, 8)


UPDATE = (
    "v.t = v.particle_age;"
    "v.a = v.particle_random_1 * 360;"
    "v.f = Math.clamp((v.t - 0.12 * v.particle_random_3) / 0.43, 0, 1);"
    "v.end = Math.clamp((v.t - 0.48) * 1.8, 0, 1);"
    "v.core = v.particle_random_2 < 0.21;"
    "v.smoke = v.particle_random_2 > 0.53;"
    "v.snap = Math.clamp(1 - Math.abs(v.t - 0.48) * 6, 0, 1);"
    "v.r = v.core ? 0 : (0.4 + 0.61 * v.particle_random_4) * (1 - v.f * v.f) + 0.78 * v.end;"
    "v.y = v.core ? 0.95 : 0.9 + (v.particle_random_3 - 0.5) * (1.48 - v.f + v.end) + 0.51 * v.end;"
    "v.s = v.core ? 0.18 * v.snap : (v.smoke ? 0.20 : 0.155) * Math.sin(v.f * 180) + 0.11 * Math.sin(v.end * 180);"
    "v.frame = v.core ? 3 : (v.t > 0.53 ? (v.end > 0.46 ? 5 : 4) : (v.smoke ? (v.f < 0.38 ? 0 : 1) : 2));"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:shade_shift",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/shade_shift"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.1},
            "minecraft:emitter_rate_instant": {"num_particles": 32},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.05"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r * Math.cos(v.a)", "v.y", "v.r * Math.sin(v.a)"],
                "rotation": "v.core ? 0 : v.a + 85 * v.f",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.core ? 1.01 * v.snap : v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 8 * COUNT,
                    "uv": [0, "8 * (v.frame)"], "uv_size": [8, 8],
                },
            },
        },
    },
}
