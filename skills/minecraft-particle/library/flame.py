"""Small flame that hangs in place and shrinks: torches, candles, burning mobs."""
from pixels import sprite, strip

REFERENCE = "minecraft:basic_flame_particle"
PREVIEW = {"every": 0.35, "width": 1.2, "height": 1.2, "floor": 0.4}
SECONDS = 3.0
SIZE = "0.1 + variable.particle_random_1 * 0.1 - variable.particle_age * 0.1"


def texture():
    rows = ["....r...",
            "...ro...",
            "...or...",
            "...yo...",
            "..oyyo..",
            "..ywyo..",
            ".oywwyo.",
            "..oyyo.."]
    return strip([sprite(rows, {"r": "ff2200", "o": "ff7c00", "y": "ffd31a", "w": "fff3b8"})], 8, 8)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:flame",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/flame"},
        },
        "components": {
            "minecraft:emitter_lifetime_expression": {},
            "minecraft:emitter_rate_manual": {"max_particles": 100},
            "minecraft:emitter_shape_sphere": {"radius": 0.025, "direction": [0, 0, 0]},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(0.6, 1.9)"},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {"texture_width": 8, "texture_height": 8, "uv": [0, 0], "uv_size": [8, 8]},
            },
        },
    },
}
