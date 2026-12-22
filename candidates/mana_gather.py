"""Blue gems that form on a shell and rush into the center: charging a spell, absorbing mana. Based on healing."""
from pixels import sprite, strip

PREVIEW = {"every": 1.8, "width": 2.8, "height": 2.8, "floor": 1.1}
SECONDS = 3.6
FRAMES = [["........", "........", "........", "...h....", "........", "........", "........", "........"],
          ["........", "........", "...h....", "..hlm...", "...m....", "........", "........", "........"],
          ["........", "...h....", "..hlm...", ".hllmd..", "..lmd...", "...d....", "........", "........"],
          ["...h....", "..hlm...", "..llm...", ".hllmmd.", "..lmd...", "..lmd...", "...d....", "........"],
          ["........", "...h....", "..hlm...", ".hllmd..", "..lmd...", "...d....", "........", "........"],
          ["........", "........", "...h....", "..hlm...", "...m....", "........", "........", "........"]]


def texture():
    return strip([sprite(rows, {"h": "e6fbff", "l": "6fd0ff", "m": "2f86f0", "d": "1c3fae"}) for rows in FRAMES], 8, 8)


SIZE = "0.08 + variable.particle_random_1 * 0.05"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mana_gather",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/mana_gather"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 1.1},
            "minecraft:emitter_rate_steady": {"spawn_rate": 26, "max_particles": 50},
            "minecraft:emitter_shape_sphere": {"radius": 1.1, "surface_only": True, "direction": "inwards"},
            "minecraft:particle_initial_speed": 0.55,
            "minecraft:particle_lifetime_expression": {"max_lifetime": 0.72},
            "minecraft:particle_motion_dynamic": {"linear_drag_coefficient": -2.6},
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
