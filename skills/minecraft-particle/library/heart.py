"""Heart that pops up a short way and stops: love, taming, healing."""
from pixels import sprite, strip

REFERENCE = "minecraft:heart_particle"
PREVIEW = {"every": 1.3, "width": 1.6, "height": 1.8, "floor": 0.3}
SECONDS = 3.9
SIZE = "0.2 + variable.particle_random_1 * 0.1"


def texture():
    rows = [".......",
            ".ll.mm.",
            "lhhmmmd",
            "lhmmmmd",
            "mmmmmdd",
            ".mmmdd.",
            "..mdd..",
            "...d..."]
    return strip([sprite(rows, {"h": "ff7d78", "l": "e23a34", "m": "bd1c1c", "d": "8a1212"})], 8, 8)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:heart",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/heart"},
        },
        "components": {
            "minecraft:emitter_lifetime_expression": {},
            "minecraft:emitter_rate_manual": {"max_particles": 100},
            "minecraft:emitter_shape_sphere": {"radius": 0.025, "direction": [0, 1, 0]},
            "minecraft:particle_initial_speed": 2.5,
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(0.3, 1.4)"},
            "minecraft:particle_motion_dynamic": {"linear_drag_coefficient": 5},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {"texture_width": 8, "texture_height": 8, "uv": [0, 0], "uv_size": [8, 8]},
            },
            "minecraft:particle_appearance_lighting": {},
        },
    },
}
