"""Green crosses that float up around a body and shrink away: healing, regeneration."""
from pixels import sprite, strip

PREVIEW = {"every": 1.2, "width": 2.4, "height": 2.8, "floor": 0.2}
SECONDS = 3.0
FRAMES = [["........", "........", "...l....", "..lhm...", "...m....", "........", "........", "........"],
          ["........", "...ll...", "...hm...", ".lhhmmm.", ".lmmmmd.", "...md...", "...dd...", "........"],
          ["...ll...", "...hm...", "...hm...", "lhhhmmmm", "lmmmmmmd", "...mm...", "...md...", "...dd..."],
          ["........", "...ll...", "...hm...", ".lhhmmm.", ".lmmmmd.", "...md...", "...dd...", "........"],
          ["........", "........", "...l....", "..lhm...", "...m....", "........", "........", "........"],
          ["........", "........", "........", "...h....", "........", "........", "........", "........"]]


def texture():
    return strip([sprite(rows, {"h": "e2ffd0", "l": "9cf27a", "m": "4fcf45", "d": "23893a"}) for rows in FRAMES], 8, 8)


SIZE = "0.09 + variable.particle_random_1 * 0.06"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:healing",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/healing"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.8},
            "minecraft:emitter_rate_steady": {"spawn_rate": 16, "max_particles": 30},
            "minecraft:emitter_shape_box": {
                "half_dimensions": [0.5, 0.5, 0.5], "offset": [0, 0.7, 0], "direction": [0, 1, 0]},
            "minecraft:particle_initial_speed": "Math.random(0.6, 1.2)",
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(0.6, 1.2)"},
            "minecraft:particle_motion_dynamic": {"linear_acceleration": [0, 0.3, 0], "linear_drag_coefficient": 1},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 48,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [8, 8], "step_UV": [0, 8],
                                 "max_frame": 6, "stretch_to_lifetime": True},
                },
            },
        },
    },
}
