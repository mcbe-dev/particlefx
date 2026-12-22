"""Brown husk that burns away from below while a pale cyan spirit slips out of the top."""
import math
import random

from pixels import grid, rgb, sprite, strip

REFERENCE = "minecraft:soul_particle"
PREVIEW = {"every": 0.5, "width": 1.6, "height": 3.0, "floor": 0.2,
           "variables": {"direction.x": "Math.random(-0.2, 0.2)", "direction.y": 1, "direction.z": "Math.random(-0.2, 0.2)"}}
SECONDS = 4.0
HUSK = ["..mmm..",
        ".mllmm.",
        "mlllmmd",
        "mkllkmd",
        "mkllkmd",
        "mlllmmd",
        ".mkkmd.",
        ".mkkmd.",
        "..mmd..",
        "...md..",
        "...d..."]
SPIRIT = [[".cw", "cwc", ".c."],
          [".cww", "cwwc", ".cwc", "..c."],
          [".www.", "wwwww", "wkwkc", "cwwc.", ".cc..", "..c.."],
          [".www.", "wkwkw", "cwwwc", ".cwc.", "..c..", "..k.."],
          [".ww.", "wkwk", "cwwc", ".cc.", ".c.."],
          ["www", "kwk", ".c.", ".c."]]
PALETTE = {"m": "6b4b39", "l": "84614b", "d": "4c3428", "k": "2c1d18", "c": "14c4cf", "w": "e9ffff"}


def place(rows, cx, top):
    left = cx - len(rows[0]) // 2
    return {(x + left, y + top): color for (x, y), color in sprite(rows, PALETTE).items()}


def husk(frame):
    rng = random.Random(9)
    body = place(HUSK, 8, 5 - min(frame, 2))
    burnt = (frame - 1.6) / 6
    if burnt <= 0:
        return body
    left = {}
    for (x, y), color in sorted(body.items()):
        depth = math.hypot((x - 7) * 1.1, (y - 13 + frame * 0.4) * 0.85) / 9 + rng.uniform(-0.03, 0.03)
        if depth > burnt:
            left[x, y] = color
        elif depth > burnt - 0.09:
            left[x, y] = rgb(PALETTE["c"])
    return left


def texture():
    frames = []
    for index in range(11):
        frame = husk(index) if index < 8 else {}
        if index >= 5:
            frame |= place(SPIRIT[index - 5], 8, [7, 5, 2, 1, 0, 0][index - 5])
        frames.append(frame)
    return strip(frames, 16, 16)


SIZE = "0.1 + variable.particle_random_1 * 0.1 + variable.particle_age * 0.2"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:soul",
            "basic_render_parameters": {"material": "particles_blend", "texture": "textures/particle/mcfx/soul"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.15},
            "minecraft:emitter_rate_instant": {"num_particles": 1},
            "minecraft:emitter_shape_point": {
                "direction": ["variable.direction.x", "variable.direction.y", "variable.direction.z"]},
            "minecraft:particle_initial_speed": "Math.random(0.5, 1.0)",
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(0.6, 1.5)"},
            "minecraft:particle_motion_dynamic": {"linear_acceleration": [0, 0.4, 0]},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 16, "texture_height": 176,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [16, 16], "step_UV": [0, 16],
                                 "max_frame": 11, "stretch_to_lifetime": True},
                },
            },
        },
    },
}
