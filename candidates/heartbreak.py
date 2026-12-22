"""Heart that pops up, cracks and falls apart in two halves: rejection, a lost pet, a broken bond. Based on heart."""
from pixels import sprite, strip

PREVIEW = {"every": 1.5, "width": 1.8, "height": 1.8, "floor": 0.4}
SECONDS = 3.0
LEFT = [".ll..", "lhhm.", "lhmm.", "mmm..", ".mmm.", "..m..", "...m."]
RIGHT = [".mm.", "mmmd", ".mmd", "mmdd", ".dd.", "dd..", "...."]
PALETTE = {"h": "ff7d78", "l": "e23a34", "m": "bd1c1c", "d": "8a1212"}
POSES = [(0, 0, 0), (0, 0, 0), (1, 0, 0), (1, 1, 0), (2, 2, 1), (2, 4, 3), (3, 6, 5), (3, 8, 7)]


def half(rows, left, top, lost):
    return {(x + left, y + top): color for (x, y), color in sprite(rows, PALETTE).items() if (x * 3 + y * 5) % 7 >= lost}


def texture():
    frames = []
    for index, (gap, drop, lag) in enumerate(POSES):
        lost = max(0, index - 5) * 2
        frame = half(LEFT, 3 - gap, 1 + drop, lost)
        frame |= half(RIGHT, 7 + gap, 1 + lag, lost)
        if index == 0:
            frame |= sprite(["............"] * 2 + [".......m....", "......mm....", "......mm....", ".......m....", "......mm....", "......d....."], PALETTE)
        frames.append(frame)
    return strip(frames, 14, 14)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:heartbreak",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/heartbreak"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {},
            "minecraft:emitter_rate_instant": {"num_particles": 1},
            "minecraft:emitter_shape_point": {"direction": [0, 1, 0]},
            "minecraft:particle_initial_speed": 2.5,
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(1.1, 1.4)"},
            "minecraft:particle_motion_dynamic": {"linear_drag_coefficient": 5},
            "minecraft:particle_appearance_billboard": {
                "size": [0.45, 0.45],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 14, "texture_height": 112,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [14, 14], "step_UV": [0, 14],
                                 "max_frame": 8, "stretch_to_lifetime": True},
                },
            },
            "minecraft:particle_appearance_lighting": {},
        },
    },
}
