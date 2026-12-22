"""White feathers that rock from side to side as they sink: angels, birds, slow falling. Based on petals."""
from pixels import sprite, strip

PREVIEW = {"every": 3.0, "width": 3.2, "height": 3.2, "floor": 0.1}
SECONDS = 4.5
SHAPES = [["......w.", "....www.", "...wwsw.", "..wwsww.", ".wwsww..", ".wsww...", ".sw.....", "s......."],
          ["....ww..", "...wwsw.", "..wwsw..", "..wswww.", ".wwsww..", "..sw....", ".s......", "........"],
          ["........", ".....ww.", "...wwsw.", "..wwsw..", ".wwsw...", "..sw....", ".s......", "........"]]


def texture():
    return strip([sprite(rows, {"w": "ffffff", "s": "b9c3d6"}) for rows in SHAPES], 8, 8)


SIZE = "0.1 + variable.particle_random_1 * 0.05"
SWING = "variable.particle_age * 200 + variable.particle_random_3 * 360"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:feathers",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/feathers"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {},
            "minecraft:emitter_rate_instant": {"num_particles": 12},
            "minecraft:emitter_shape_sphere": {"radius": 0.3, "offset": [0, 1.6, 0], "direction": "outwards"},
            "minecraft:particle_initial_speed": "Math.random(1, 2.6)",
            "minecraft:particle_initial_spin": {"rotation": "Math.random(-40, 40)", "rotation_rate": 0},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(3, 4)"},
            "minecraft:particle_motion_dynamic": {
                "linear_acceleration": [f"Math.cos({SWING}) * 2.2", -1.3, f"Math.sin({SWING}) * 0.8"],
                "linear_drag_coefficient": 2.4,
                "rotation_acceleration": f"Math.cos({SWING}) * 220",
                "rotation_drag_coefficient": 1.5},
            "minecraft:particle_motion_collision": {"collision_radius": 0.05, "collision_drag": 10},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {"texture_width": 8, "texture_height": 24,
                       "uv": [0, "Math.floor(variable.particle_random_2 * 3) * 8"], "uv_size": [8, 8]},
            },
            "minecraft:particle_appearance_lighting": {},
        },
    },
}
