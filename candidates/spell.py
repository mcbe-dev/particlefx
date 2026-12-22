"""Curl of magic that winds up and closes on itself as it floats up. The host sets variable.color (r, g, b)."""
from pixels import rgb, strip

REFERENCE = "minecraft:mobspell_emitter"
PREVIEW = {"every": 0.12, "width": 1.6, "height": 2.4, "floor": 0.2,
           "variables": {"color.r": 0.55, "color.g": 0.25, "color.b": 0.85, "color.a": 1}}
SECONDS = 3.0
CURL = [(1, 7), (0, 6), (0, 5), (0, 4), (0, 3), (0, 2), (1, 1), (2, 0), (3, 0), (4, 0), (5, 0), (6, 1), (7, 2), (7, 3),
        (7, 4), (7, 5), (6, 6), (5, 7), (4, 7), (3, 6), (2, 5), (2, 4), (2, 3), (3, 2), (4, 2), (5, 3), (5, 4), (4, 4)]
SPANS = [(0, 12), (0, 19), (3, 28), (7, 28), (11, 28), (15, 28), (19, 28), (24, 28)]
TAIL = {0: "8f8f8f", 1: "c4c4c4"}


def texture():
    return strip([{cell: rgb(TAIL.get(index, "ffffff")) for index, cell in enumerate(CURL[start:end])}
                  for start, end in SPANS], 8, 8)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spell",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/spell"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {},
            "minecraft:emitter_rate_instant": {"num_particles": 1},
            "minecraft:emitter_shape_custom": {
                "direction": ["Math.random(-0.25, 0.25)", "Math.random(0, 1)", "Math.random(-0.25, 0.25)"]},
            "minecraft:particle_initial_speed": "Math.random(0.7, 1.5)",
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(0.85, 1.35)"},
            "minecraft:particle_motion_dynamic": {
                "linear_acceleration": ["variable.particle_random_1 - 0.5 - variable.particle_age",
                                        "1 - variable.particle_age * 0.52",
                                        "variable.particle_random_2 - 0.5 - variable.particle_age"]},
            "minecraft:particle_appearance_billboard": {
                "size": [0.125, 0.125],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 64,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [8, 8], "step_UV": [0, 8],
                                 "max_frame": 8, "stretch_to_lifetime": True},
                },
            },
            "minecraft:particle_appearance_tinting": {
                "color": ["variable.color.r", "variable.color.g", "variable.color.b", 1]},
            "minecraft:particle_appearance_lighting": {},
        },
    },
}
