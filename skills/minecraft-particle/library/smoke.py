"""Dark smoke that starts as a ragged puff, rises and crumbles into single pixels."""
import math
import random

from pixels import grid, rgb, strip

REFERENCE = "minecraft:basic_smoke_particle"
PREVIEW = {"every": 0.1, "width": 1.6, "height": 2.4, "floor": 0.1}
SECONDS = 3.0
COUNTS = [33, 25, 17, 12, 8, 5, 3, 1]


def texture():
    frames = []
    for index, count in enumerate(COUNTS):
        rng = random.Random(40 + index)
        ranked = sorted(grid(8, 8), key=lambda c: math.hypot(c[0] - 3.5, c[1] - 3.7)
                        + (c[0] * 3 + c[1] * 5 + index) % 4 * 0.95 + rng.uniform(0, 2.2))
        frames.append({cell: rgb("ffffff") for cell in ranked[:count]})
    return strip(frames, 8, 8)


SHADE = "variable.particle_random_1 * 0.5"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:smoke",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/smoke"},
        },
        "components": {
            "minecraft:emitter_lifetime_expression": {},
            "minecraft:emitter_rate_manual": {"max_particles": 50},
            "minecraft:emitter_shape_custom": {"direction": ["Math.random(-0.1, 0.1)", 1, "Math.random(-0.1, 0.1)"]},
            "minecraft:particle_initial_speed": 0.95,
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(0.4, 1.4)"},
            "minecraft:particle_motion_dynamic": {"linear_acceleration": [0, 0.45, 0]},
            "minecraft:particle_appearance_billboard": {
                "size": [0.1, 0.1],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 64,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [8, 8], "step_UV": [0, 8],
                                 "max_frame": 8, "stretch_to_lifetime": True},
                },
            },
            "minecraft:particle_appearance_tinting": {"color": [SHADE, SHADE, SHADE, 1]},
            "minecraft:particle_appearance_lighting": {},
        },
    },
}
