"""Gravity well: violet fragments spiral into a dark core, then recoil in a brief shock."""
from pixels import sprite, strip

TAGS = ["magic", "orbit", "burst"]
PREVIEW = {"every": 1.65, "width": 4, "height": 3.7, "floor": 0}
SECONDS = 4.95

PALETTE = {"w": "ffdcff", "p": "e675ff", "v": "8642db", "d": "411774", "k": "170f29"}
ART = [
    ["......vvvv......", "....vvppppvv....", "..vvppwwwwppvv..", "..vpwwddddwwpv..", ".vpwddkkkkddwpv.", ".vpwdkkkkkkdwpv.", "vpwdkkkkkkkkdwpv", "vpwdkkkkkkkkdwpv", "vpwdkkkkkkkkdwpv", "vpwdkkkkkkkkdwpv", ".vpwdkkkkkkdwpv.", ".vpwddkkkkddwpv.", "..vpwwddddwwpv..", "..vvppwwwwppvv..", "....vvppppvv....", "......vvvv......"],
    ["", "", "", "", "", ".......w........", "......wwp.......", ".....pwwpv......", "......ppv.......", ".......v........"],
    ["", "", "", "", "", "", ".......p........", "......pwv.......", ".......v........"],
    ["", "", "", "", ".......w........", ".......w........", "......pwp.......", "...ppwwwwwpp....", "......pwp.......", ".......w........", ".......w........"],
]


def texture():
    return strip([sprite(rows, PALETTE) for rows in ART], 16, 16)


UPDATE = (
    "v.t = v.particle_age;"
    "v.u = Math.clamp((v.t - v.particle_random_2 * 0.34) / 0.64, 0, 1);"
    "v.kick = Math.clamp((v.t - 1.02) / 0.34, 0, 1);"
    "v.core = v.particle_random_3 < 0.14;"
    "v.a = v.particle_random_1 * 360 + v.u * v.u * 196;"
    "v.r = v.core ? 0 : (1 - v.u * v.u) * (0.92 + 0.77 * v.particle_random_4) + 1.52 * v.kick * (2 - v.kick);"
    "v.y = 1.24 + (v.core ? 0 : (v.particle_random_3 - 0.57) * ((1 - v.u) * 2.15 + 0.55 * v.kick));"
    "v.s = v.core ? (v.t < 1.02 ? (0.29 + 0.27 * v.t) * Math.clamp(Math.min(v.t * 6, (1.02 - v.t) * 7), 0, 1) : 1.52 * Math.max(0, 1 - v.kick * 3)) : (v.kick > 0 ? 0.27 * (1 - v.kick) : 0.38 * Math.clamp(Math.min(v.u * 6, (1 - v.u) * 8), 0, 1));"
    "v.frame = v.core ? (v.t < 1.02 ? 0 : 3) : (v.particle_random_4 < 0.52 ? 1 : 2);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:void_crush",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/void_crush"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.1},
            "minecraft:emitter_rate_instant": {"num_particles": 56},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.43"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r * Math.cos(v.a)", "v.y", "v.r * Math.sin(v.a)"],
                "rotation": "v.core ? 0 : v.a",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 16, "texture_height": 16 * len(ART),
                    "uv": [0, "16 * v.frame"], "uv_size": [16, 16],
                },
            },
        },
    },
}
