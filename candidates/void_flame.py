"""Purple flame that licks and drifts up as it shrinks: cursed torches, void magic. Based on flame."""
from pixels import sprite, strip

PREVIEW = {"every": 0.25, "width": 1.2, "height": 1.4, "floor": 0.3}
SECONDS = 3.0
FRAMES = [["...d....", "...dm...", "...mm...", "..dlm...", "..mllm..", "..mwlm..", ".mlwwlm.", "..mllm.."],
          ["....d...", "...m....", "...md...", "...lm...", "..mllm..", ".mlwlm..", ".mlwwlm.", "..mllm.."],
          ["........", "....d...", "...dm...", "...mlm..", "..mllm..", "..mlwm..", ".mlwwlm.", "..mllm.."],
          ["..d.....", "...d....", "..dm....", "..mlm...", "..mllm..", "..mwllm.", ".mlwwlm.", "..mllm.."]]


def texture():
    return strip([sprite(rows, {"d": "4a128f", "m": "8a2be0", "l": "cf7dff", "w": "f8e4ff"}) for rows in FRAMES], 8, 8)


SIZE = "0.11 + variable.particle_random_1 * 0.08 - variable.particle_age * 0.1"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:void_flame",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/void_flame"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {},
            "minecraft:emitter_rate_instant": {"num_particles": 1},
            "minecraft:emitter_shape_sphere": {"radius": 0.03, "direction": [0, 1, 0]},
            "minecraft:particle_initial_speed": "Math.random(0.05, 0.25)",
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(0.6, 1.4)"},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 32,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [8, 8], "step_UV": [0, 8],
                                 "frames_per_second": 8, "max_frame": 4, "loop": True},
                },
            },
        },
    },
}
