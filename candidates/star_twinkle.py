"""Gold stars that flash open, wink and drift down: rewards, rare loot, level ups. Based on crit."""
from pixels import rgb, strip

PREVIEW = {"every": 1.2, "width": 2.4, "height": 2.4, "floor": 0.9}
SECONDS = 3.6
POINTS = [0, 1, 2, 3, 2, 1, 3, 2, 1, 0]
BODY = [0, 0, 1, 1, 1, 0, 1, 1, 0, 0]


def star(point, body):
    frame = {}
    for x in range(-body, body + 1):
        for y in range(-body, body + 1):
            frame[x + 4, y + 4] = rgb("e08a10" if x + y > 0 and x and y else "ffc928")
    for reach in range(-point, point + 1):
        tone = "fffbe0" if abs(reach) <= max(0, point - 2) else "ffe27a" if abs(reach) < point or point < 2 else "ffc928"
        frame[reach + 4, 4] = frame[4, reach + 4] = rgb(tone)
    return frame


def texture():
    return strip([star(point, body) for point, body in zip(POINTS, BODY)], 8, 8)


SIZE = "0.07 + variable.particle_random_1 * 0.07"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:star_twinkle",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/star_twinkle"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {},
            "minecraft:emitter_rate_instant": {"num_particles": 14},
            "minecraft:emitter_shape_sphere": {"radius": 0.25, "direction": "outwards"},
            "minecraft:particle_initial_speed": "Math.random(1.5, 3.5)",
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(0.5, 1.1)"},
            "minecraft:particle_motion_dynamic": {"linear_acceleration": [0, -1.2, 0], "linear_drag_coefficient": 4},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 80,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [8, 8], "step_UV": [0, 8],
                                 "max_frame": 10, "stretch_to_lifetime": True},
                },
            },
        },
    },
}
