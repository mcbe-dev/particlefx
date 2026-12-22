"""White flash that opens into an icy ring with spikes, then snaps into shards: freezing blasts. Based on blast."""
import math

from pixels import angle_of, grid, rgb, strip

PREVIEW = {"every": 1.0, "width": 3.0, "height": 3.0, "floor": 1.2}
SECONDS = 3.0
RADII = [1.8, 3.4, 5.0, 6.6, 7.8, 8.7, 9.2, 9.6]
WIDTHS = [2.0, 4.2, 4.0, 3.6, 3.0, 2.4, 2.0, 1.4]
SPIKES = 8


def texture():
    frames = []
    for index, (radius, width) in enumerate(zip(RADII, WIDTHS)):
        frame = {}
        for x, y in grid(24, 24):
            away, angle = math.hypot(x - 11.5, y - 11.5), angle_of(x, y, 11.5, 11.5)
            offset = abs((angle + 11) % (360 / SPIKES) - 180 / SPIKES) / (180 / SPIKES)
            tip = radius + (1 - offset) * min(index, 3) * 0.8
            if not tip - width < away <= tip:
                continue
            if index >= 5 and offset > [0.7, 0.45, 0.25][index - 5]:
                continue
            depth = (tip - away) / width
            frame[x, y] = rgb("ffffff" if index < 1 or depth < 0.35 else "a5ecff" if depth < 0.7 else "4fb4ee")
        frames.append(frame)
    return strip(frames, 24, 24)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:frost_nova",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/frost_nova"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {},
            "minecraft:emitter_rate_instant": {"num_particles": 1},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_initial_speed": 0,
            "minecraft:particle_lifetime_expression": {"max_lifetime": 0.55},
            "minecraft:particle_appearance_billboard": {
                "size": [0.75, 0.75],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 24, "texture_height": 192,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [24, 24], "step_UV": [0, 24],
                                 "max_frame": 8, "stretch_to_lifetime": True},
                },
            },
        },
    },
}
