"""Meadow disturbance: amber and blue butterflies lift from grass, flutter and drift apart."""
from pixels import sprite, strip

PREVIEW = {"every": 3.6, "width": 3.0, "height": 3.0, "floor": 0.0}
SECONDS = 7.20

COUNT = 8
PALETTE = {"k": "302131", "d": "6c3430", "b": "c75424", "m": "ff9927", "w": "ffe7a5"}
WINGS = [
    [".kkk....", "kwmmkk..", "kmwmmmk.", "kbmmmbk.", "kbbmbbkk", ".kbbdbbk", "..kkdddk", ".kmmmbdk", "kwmmbbkk", "kbmbbdk.", ".kwbdk..", "..kkk..."],
    ["........", "........", ".kkkk...", "kwmmmkk.", "kbmwmmbk", ".kbbmbbk", "..kkdddk", "..kmmmbk", ".kwmbbdk", "..kbbdk.", "...kkk.."],
    ["........", "........", "........", "........", "........", "......kk", "....kmbk", "...kmmbk", "..kwmbdk", "..kbbkk.", "...kkk.."],
]
BODY = [".."] * 4 + ["kk", "kk", "dd", "kk", "kk"] + [".."] * 3


def texture():
    frames = []
    for colors in (PALETTE, dict(PALETTE, d="313085", b="366ac9", m="55ddea", w="defaff")):
        for pose in (0, 1, 2, 1):
            wing = WINGS[pose] + ["........"] * (12 - len(WINGS[pose]))
            rows = [a + b + a[::-1] for a, b in zip(wing, BODY)]
            frames.append({(x, y+3): c for (x, y), c in sprite(rows, colors).items()})
    return strip(frames, 18, 18)


UPDATE = (
    "v.age = v.particle_age;"
    "v.t = v.age / v.particle_lifetime;"
    "v.a = v.particle_random_2 * 360;"
    "v.r = 0.3 + v.t * 0.74;"
    "v.sway = 0.22 * Math.sin(v.age * 290 + v.a);"
    "v.y = 0.13 + v.t * (1.12 + 0.77 * v.particle_random_3) + 0.13 * Math.sin(v.age * 410 + v.a);"
    "v.s = (0.19 + 0.1 * v.particle_random_4) * Math.clamp(Math.min(v.t, 1 - v.t) * 7, 0, 1);"
    "v.frame = Math.mod(Math.floor(v.age * (12 + v.particle_random_1 * 5)), 4);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:meadow_wings",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/meadow_wings"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 1.07},
            "minecraft:emitter_rate_steady": {"spawn_rate": 7, "max_particles": 40},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.93 + 0.37 * v.particle_random_4"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r * Math.cos(v.a) + v.sway", "v.y", "v.r * Math.sin(v.a) + 0.12 * Math.sin(220 * v.age)"],
                "rotation": "-22 * Math.cos(v.age * 290 + v.a)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 18, "texture_height": 18 * COUNT,
                    "uv": [0, "18 * (v.frame + (v.particle_random_1 > 0.54 ? 4 : 0))"], "uv_size": [18, 18],
                },
            },
        },
    },
}
