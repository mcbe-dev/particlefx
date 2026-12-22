"""Low green cloud whose puffs swell, sag and crumble: poison areas, swamp gas. Based on smoke."""
import math
import random

from pixels import grid, rgb, strip

PREVIEW = {"every": 2.2, "width": 3.0, "height": 2.2, "floor": 0.1}
SECONDS = 4.4
SWELL = [0.45, 0.75, 0.95, 1.0, 1.0, 0.95, 0.85, 0.7]
HOLES = [0, 0, 0, 0.04, 0.14, 0.32, 0.58, 0.82]
LUMPS = [(6, 8.6, 3.0), (10.4, 7.8, 3.2), (8.4, 11, 2.9), (7.6, 5.4, 2.4), (3.4, 10.2, 1.7), (12.8, 10.6, 1.9)]


def texture():
    frames = []
    for index, (swell, holes) in enumerate(zip(SWELL, HOLES)):
        rng, frame = random.Random(70), {}
        crumble = {cell: rng.random() for cell in grid(16, 16)}
        for x, y in grid(16, 16):
            light = None
            for cx, cy, radius in LUMPS:
                cx, cy, reach = 8 + (cx - 8) * swell, 9 + (cy - 9) * swell, radius * swell
                if math.hypot(x + 0.5 - cx, y + 0.5 - cy) <= reach:
                    height = (cx - x - 0.5) * 0.5 + (cy - y - 0.5)
                    light = max(height / reach, -9 if light is None else light)
            if light is not None and crumble[x, y] >= holes:
                frame[x, y] = rgb("b4d65e" if light > 0.5 else "8fb845" if light > -0.45 else "6d9638", 140)
        frames.append(frame)
    return strip(frames, 16, 16)


SIZE = "0.18 + variable.particle_random_1 * 0.14"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:poison_cloud",
            "basic_render_parameters": {"material": "particles_blend", "texture": "textures/particle/mcfx/poison_cloud"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 1.4},
            "minecraft:emitter_rate_steady": {"spawn_rate": 14, "max_particles": 40},
            "minecraft:emitter_shape_box": {
                "half_dimensions": [0.8, 0.3, 0.8], "offset": [0, 0.45, 0], "direction": "outwards"},
            "minecraft:particle_initial_speed": "Math.random(0.1, 0.35)",
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(0.9, 1.7)"},
            "minecraft:particle_motion_dynamic": {"linear_acceleration": [0, 0.3, 0], "linear_drag_coefficient": 0.8},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 16, "texture_height": 128,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [16, 16], "step_UV": [0, 16],
                                 "max_frame": 8, "stretch_to_lifetime": True},
                },
            },
            "minecraft:particle_appearance_lighting": {},
        },
    },
}
