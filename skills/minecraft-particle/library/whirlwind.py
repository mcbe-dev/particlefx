"""Curls of wind that climb around a widening funnel: tornadoes, dashes, wind magic. Based on spell."""
from pixels import rgb, strip

PREVIEW = {"every": 2.6, "width": 2.8, "height": 3.0, "floor": 0.1}
SECONDS = 5.2
CURL = [(0, 5), (1, 6), (2, 6), (3, 6), (4, 6), (5, 6), (6, 5), (7, 4), (7, 3), (6, 2), (5, 1), (4, 1), (3, 2), (3, 3), (4, 4)]
SPANS = [(0, 3), (0, 6), (0, 9), (0, 12), (1, 15), (4, 15), (7, 15), (10, 15), (12, 15)]
TAIL = {0: "8fa3b4", 1: "8fa3b4", 2: "c3d2dc"}


def texture():
    return strip([{cell: rgb(TAIL.get(index, "f4fbff")) for index, cell in enumerate(CURL[start:end])}
                  for start, end in SPANS], 8, 8)


SIZE = "0.12 + variable.particle_random_1 * 0.06"
ANGLE = "variable.particle_random_2 * 360 + variable.particle_age * 420"
RADIUS = "(0.15 + variable.particle_age * 0.6)"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:whirlwind",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/whirlwind"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 1.6},
            "minecraft:emitter_rate_steady": {"spawn_rate": 26, "max_particles": 60},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(0.9, 1.4)"},
            "minecraft:particle_motion_parametric": {
                "relative_position": [f"Math.cos({ANGLE}) * {RADIUS}",
                                      "variable.particle_age * 1.5 + variable.particle_random_3 * 0.2",
                                      f"Math.sin({ANGLE}) * {RADIUS}"]},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 72,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [8, 8], "step_UV": [0, 8],
                                 "max_frame": 9, "stretch_to_lifetime": True},
                },
            },
            "minecraft:particle_appearance_lighting": {},
        },
    },
}
