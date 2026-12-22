"""Spinning gold coins spring up and turn to glints when a bounty drops."""
from pixels import rgb, sprite, strip

PREVIEW = {"every": 1.4, "width": 2.3, "height": 2.3, "floor": 0.12}
SECONDS = 4.2


def texture():
    palette = {"w": "fffdd5", "l": "ffea69", "g": "ffb51c", "d": "b35a13"}
    face = sprite(["..lllg..", ".lwwggd.", ".lllggd.", ".lglggd.",
                   ".lggggd.", ".gggggd.", "..gddd.."], palette)
    turn = sprite(["...lg...", "..lwgd..", "..llgd..", "..lggd..",
                   "..lggd..", "..gggd..", "...gd..."], palette)
    edge = sprite(["...lg...", "...wd...", "...ld...", "...gd...",
                   "...gd...", "...gd...", "...gd..."], palette)
    star = sprite(["........", "....l...", "....w...", "..lwwwl.", "....w...", "....l..."], palette)
    dot = {(4, 3): rgb("ffe361")}
    return strip([turn, face, turn, edge, turn, face, turn, edge, turn, face, star, dot], 8, 8)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:loot_coins",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/loot_coins"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.1},
            "minecraft:emitter_rate_instant": {"num_particles": 5},
            "minecraft:emitter_shape_point": {"direction": ["Math.random(-0.45, 0.45)", 1, "Math.random(-0.45, 0.45)"]},
            "minecraft:particle_initial_speed": "Math.random(3.75, 4.3)",
            "minecraft:particle_lifetime_expression": {"max_lifetime": "0.64 + variable.particle_random_3 * 0.15"},
            "minecraft:particle_motion_dynamic": {"linear_acceleration": [0, -8, 0]},
            "minecraft:particle_appearance_billboard": {
                "size": [0.15, 0.15],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 96,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [8, 8], "step_UV": [0, 8],
                                 "max_frame": 12, "stretch_to_lifetime": True},
                },
            },
        },
    },
}
