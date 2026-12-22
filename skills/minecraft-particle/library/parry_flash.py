"""Hot sparks fly out from a successful block, cool and fall."""
from pixels import rgb, sprite, strip

PREVIEW = {"every": 1, "width": 2.5, "height": 2.5, "floor": 1}
SECONDS = 3


def texture():
    colors = {"w": "fffde5", "l": "ffe577", "g": "ffad28", "r": "f86924"}
    flash = sprite(["..l..", "..w..", "lwwwl", "..w..", "..l.."], colors)
    chip = sprite([".....", ".....", "..wl.", "..gg."], colors)
    ember = sprite([".....", ".....", "..l..", "..r.."], colors)
    return strip([flash, chip, chip, ember, {(2, 2): rgb("ffad28")}, {(2, 2): rgb("f86924")}], 6, 6)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:parry_flash",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/parry_flash"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.1},
            "minecraft:emitter_rate_instant": {"num_particles": 22},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_initial_speed": [
                "Math.cos(360 * variable.particle_random_1) * (1.1 + 3.4 * variable.particle_random_4)",
                "-2 + 6 * variable.particle_random_2",
                "Math.sin(360 * variable.particle_random_1) * (1.1 + 3.4 * variable.particle_random_4)"],
            "minecraft:particle_lifetime_expression": {"max_lifetime": "0.31 + 0.24 * variable.particle_random_3"},
            "minecraft:particle_motion_dynamic": {"linear_acceleration": [0, -6, 0], "linear_drag_coefficient": 4},
            "minecraft:particle_appearance_billboard": {
                "size": ["0.085 + 0.055 * variable.particle_random_4", "0.085 + 0.055 * variable.particle_random_4"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6, "texture_height": 36,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [6, 6], "step_UV": [0, 6],
                                 "max_frame": 6, "stretch_to_lifetime": True},
                },
            },
        },
    },
}
