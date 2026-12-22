"""Freeze detonation: fractured ice splinters fly out through a short burst of cold mist."""
from pixels import sprite, strip

PREVIEW = {"every": 1.25, "width": 3.15, "height": 3.15, "floor": 0}
SECONDS = 3.75

COUNT = 6
PALETTE = {"w": "f2ffff", "a": "a7f5ff", "b": "56caff", "d": "4975d9", "s": "799cce"}
ART = [
    ["....w...", "...ww...", "...wa...", "..wwab..", "..waab..", "..wabd..", "..abd...", "..bd...."],
    ["", "..wa....", "..wwab..", "...wabb.", "...abd..", "...bd..."],
    ["", "...a....", "...w....", ".awwwa..", "...w....", "...a...."],
    ["...ww...", ".wwwwa..", ".waaaaa.", "waaabaa.", ".aaabbbb", "..bbbbb.", "...sss.."],
    ["...aa...", ".aa.aa..", "wa...ab.", ".a....ab", "ba...bb.", ".bb.bbb."],
    ["", ".a..b...", ".......a", "..b.....", ".....b..", "...s...."],
]


def texture():
    return strip([sprite(rows, PALETTE) for rows in ART], 8, 8)


UPDATE = (
    "v.t = v.particle_age / v.particle_lifetime;"
    "v.a = v.particle_random_1 * 360;"
    "v.mist = v.particle_random_2 < 0.23;"
    "v.glint = v.particle_random_2 > 0.83;"
    "v.ease = 1 - (1 - v.t) * (1 - v.t);"
    "v.r = (v.mist ? 0.58 : 0.85 + 0.53 * v.particle_random_4) * v.ease;"
    "v.y = v.mist ? 0.45 + 0.6 * v.t : (1 - v.t) * (0.49 + (0.32 + 5.3 * v.particle_random_3) * v.t);"
    "v.s = (v.mist ? 0.27 : (v.glint ? 0.12 : 0.09 + 0.14 * v.particle_random_3)) * Math.clamp((1 - v.t) * 3.5, 0, 1);"
    "v.frame = v.mist ? 3 + Math.min(2, Math.floor(v.t * 3)) : (v.glint ? 2 : (v.particle_random_2 > 0.55 ? 0 : 1));"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:frost_shatter",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/frost_shatter"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.1},
            "minecraft:emitter_rate_instant": {"num_particles": 32},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "0.38 + 0.51 * v.particle_random_2"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r * Math.cos(v.a)", "v.y", "v.r * Math.sin(v.a)"],
                "rotation": "v.glint ? 0 : (v.a + 300 * v.t * (v.particle_random_4 - 0.5))",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 8 * COUNT,
                    "uv": [0, "8 * (v.frame)"], "uv_size": [8, 8],
                },
            },
        },
    },
}
