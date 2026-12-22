"""Pale four-point spark thrown off a hit that reddens as it drops. The host sets variable.direction."""
from pixels import rgb, strip

REFERENCE = "minecraft:basic_crit_particle"
PREVIEW = {"every": 0.35, "burst": 5, "width": 1.6, "height": 1.6, "floor": 0.6,
           "variables": {"direction.x": "Math.random(-1, 1)", "direction.y": "Math.random(-0.4, 1)",
                         "direction.z": "Math.random(-1, 1)"}}
SECONDS = 2.8
ARMS = [0, 1, 2, 2, 3, 3, 3, 3]
FILL = [1, 2, 0, 2, 2, 1, 2, 1]


def texture():
    frames = []
    for arm, fill in zip(ARMS, FILL):
        frame = {}
        for step in range(-arm, arm + 1):
            for x, y in ((step, step), (step, -step)):
                frame[x + 4, y + 4] = rgb("ffffff")
        for reach in range(-fill, fill + 1):
            for x, y in ((reach, 0), (0, reach)):
                frame.setdefault((x + 4, y + 4), rgb("cfcfcf"))
        frames.append(frame)
    return strip(frames, 8, 8)


SIZE = "0.1 + variable.particle_random_1 * 0.05"
WARM, COOL = "variable.particle_random_1 * 0.3 + 0.6", "variable.particle_random_2 * 0.3 + 0.6"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crit",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/crit"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.15},
            "minecraft:emitter_rate_instant": {"num_particles": 1},
            "minecraft:emitter_shape_point": {
                "direction": ["variable.direction.x", "variable.direction.y", "variable.direction.z"]},
            "minecraft:particle_initial_speed": 2,
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(0.22, 0.48)"},
            "minecraft:particle_motion_dynamic": {"linear_acceleration": [0, -10, 0], "linear_drag_coefficient": 10},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 64,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [8, 8], "step_UV": [0, 8],
                                 "max_frame": 8, "stretch_to_lifetime": True},
                },
            },
            "minecraft:particle_appearance_tinting": {
                "color": {"interpolant": "variable.particle_age / variable.particle_lifetime",
                          "gradient": {"0.0": [WARM, COOL, COOL, 1], "1.0": [WARM, 0.5, 0.3, 1]}}},
            "minecraft:particle_appearance_lighting": {},
        },
    },
}
