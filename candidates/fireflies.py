"""Yellow-green fireflies that wander slowly over grass and blink: summer nights, swamps, meadows. Based on star_twinkle."""
from pixels import sprite, strip

PREVIEW = {"every": 8, "width": 4.8, "height": 3.0, "floor": 0.0}
SECONDS = 12.0
TONES = {"w": "fdffd6", "y": "f3f56a", "g": "b4d930", "d": "5f8a1e", "k": "4a5a1c"}
STAGES = [["........", "........", "........", "...k....", "........", "........", "........", "........"],
          ["........", "........", "........", "...gd...", "...dd...", "........", "........", "........"],
          ["........", "........", "...d....", "...yg...", "..dgg...", "........", "........", "........"],
          ["........", "........", "...gd...", "..gwyd..", "..gyyd..", "...dd...", "........", "........"],
          ["........", "...dd...", "..gyg.d.", ".dywwg..", ".gywygd.", "..dggd..", "...d....", "........"]]
BLINKS = [0, 1, 2, 3, 4, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0,
          0, 1, 2, 3, 4, 3, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0]


def texture():
    return strip([sprite(STAGES[stage], TONES) for stage in BLINKS], 8, 8)


SIZE = "0.07 + variable.particle_random_1 * 0.04"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:fireflies",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/fireflies"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 8},
            "minecraft:emitter_rate_steady": {"spawn_rate": 1.8, "max_particles": 14},
            "minecraft:emitter_shape_box": {
                "half_dimensions": [2, 0.55, 2], "offset": [0, 1.1, 0],
                "direction": ["Math.random(-1, 1)", "Math.random(-0.2, 0.2)", "Math.random(-1, 1)"]},
            "minecraft:particle_initial_speed": "Math.random(0.15, 0.3)",
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(4, 7)"},
            "minecraft:particle_motion_dynamic": {
                "linear_acceleration": [
                    "0.28 * Math.cos(variable.particle_age * (60 + variable.particle_random_2 * 50) + variable.particle_random_3 * 360)",
                    "0.25 * Math.cos(variable.particle_age * (110 + variable.particle_random_3 * 60) + variable.particle_random_4 * 360)",
                    "0.28 * Math.sin(variable.particle_age * (60 + variable.particle_random_4 * 50) + variable.particle_random_2 * 360)"],
                "linear_drag_coefficient": 0.3},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 256,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [8, 8], "step_UV": [0, 8],
                                 "max_frame": 32, "stretch_to_lifetime": True},
                },
            },
        },
    },
}
