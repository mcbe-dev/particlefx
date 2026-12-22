"""Skull that condenses from purple haze, drops its jaw and burns away from below: curses, death marks. Based on soul."""
import math
import random

from pixels import grid, rgb, sprite, strip

PREVIEW = {"every": 1.6, "width": 1.6, "height": 2.4, "floor": 0.5}
SECONDS = 3.2
SKULL = ["..lllll..", ".lwwwwlm.", "lwwwwwlmd", "lkwwwllkd", "lkkwwlkkd", "lkpkwkpkd", "mllwkllmd", ".mlkkkmd."]
JAW = [".lkmkmkd.", "..mmmdd.."]
PALETTE = {"w": "f1ecdc", "l": "d3cab4", "m": "a89c88", "d": "6f6459", "k": "20122e", "p": "c64bff"}
HAZE = ["5a1f8f", "8a35cf", "c273ff"]
CENTER = 7.5, 7.5


def haze(radius, density, seed):
    rng = random.Random(seed)
    frame = {}
    for x, y in grid(16, 16):
        away = math.hypot(x - CENTER[0], y - CENTER[1])
        if away <= radius and rng.random() < density:
            frame[x, y] = rgb(HAZE[2 if away < radius * 0.4 else 1 if away < radius * 0.75 else 0])
    return frame


def skull(open_jaw, burnt):
    rng = random.Random(4)
    rows = SKULL + [".mkkkkkd."] * open_jaw + JAW
    body = {(x + 3, y + 2): color for (x, y), color in sprite(rows, PALETTE).items()}
    if not burnt:
        return body
    left = {}
    for (x, y), color in sorted(body.items()):
        depth = (13.5 - y) / 12 + abs(x - 7) * 0.03 + rng.uniform(-0.05, 0.05)
        if depth > burnt:
            left[x, y] = color
        elif depth > burnt - 0.13:
            left[x, y] = rgb(HAZE[2] if depth > burnt - 0.06 else HAZE[1])
    return left


def texture():
    frames = [haze(2.2, 0.8, 1), haze(4.2, 0.7, 2), haze(6, 0.5, 3) | skull(0, 0), skull(0, 0), skull(1, 0), skull(1, 0),
              skull(0, 0), skull(0, 0.3), skull(0, 0.55), skull(0, 0.78), skull(0, 0.98)]
    return strip(frames, 16, 16)


SIZE = "0.34 + variable.particle_age * 0.06"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:curse_skull",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/curse_skull"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {},
            "minecraft:emitter_rate_instant": {"num_particles": 1},
            "minecraft:emitter_shape_point": {"direction": [0, 1, 0]},
            "minecraft:particle_initial_speed": 0.5,
            "minecraft:particle_lifetime_expression": {"max_lifetime": 1.4},
            "minecraft:particle_motion_dynamic": {"linear_acceleration": [0, 0.3, 0]},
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
