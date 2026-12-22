"""Chance roll: a brass-edged ivory die tips over three successive ground edges."""
from pixels import sprite, strip

PREVIEW = {"every": 3.0, "width": 3.85, "height": 3.85, "floor": 0.0}
SECONDS = 6.00

COUNT = 6
PALETTE = {"k": "492d26", "o": "b16829", "g": "efb744", "w": "fffbdb", "p": "efdbab",
           "d": "392435", "r": "dc3433", "s": "aa8c75"}


def texture():
    frames = []
    for number in range(1, 7):
        face = []
        for y in range(16):
            row = []
            for x in range(16):
                edge = min(x, y, 15-x, 15-y)
                corner = min(x, 15-x) + min(y, 15-y)
                row.append("k" if corner == 0 else "g" if corner < 3 else
                           "o" if edge == 0 else "s" if max(x, y) == 14 else
                           "w" if min(x, y) < 3 or x+y < 12 else "p")
            face.append(row)
        pips = []
        if number % 2:
            pips.append((7, 7))
        if number >= 2:
            pips.extend([(4, 4), (11, 11)])
        if number >= 4:
            pips.extend([(4, 11), (11, 4)])
        if number == 6:
            pips.extend([(4, 7), (11, 7)])
        for cx, cy in pips:
            r = 2 if number == 1 else 1
            for y in range(-r, r+1):
                for x in range(-r, r+1):
                    if number == 6 and (abs(x)+abs(y) == 2 or y == 1):
                        continue
                    face[cy+y][cx+x] = "r" if number == 1 else "d"
        frames.append(sprite(face, PALETTE))
    return strip(frames, 16, 16)


UPDATE = (
    "v.birth = 2.8 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.i = Math.clamp(Math.floor(v.birth * 20 - 0.001), 0, 5);"
    "v.roll = Math.clamp((v.t - 0.58) * 1.85, 0, 3);"
    "v.step = Math.floor(v.roll);"
    "v.angle = 90 * (v.roll - v.step);"
    "v.a = 90 * v.i - 90 * v.roll;"
    "v.s = 0.39 * Math.clamp(Math.min(v.t - 0.31, 2.8 - v.t) * 6, 0, 1);"
    "v.cx = 0.78 * (v.step - 1.5) + 0.39 * (1 - Math.cos(v.angle) + Math.sin(v.angle));"
    "v.cy = v.s * (Math.cos(v.angle) + Math.sin(v.angle));"
    "v.nx = v.i < 4 ? Math.cos(v.a) : 0;"
    "v.ny = v.i < 4 ? Math.sin(v.a) : 0;"
    "v.nz = v.i < 4 ? 0 : (v.i == 4 ? 1 : -1);"
    "v.tile = v.i == 0 ? 0 : (v.i == 1 ? 2 : (v.i == 2 ? 5 : (v.i == 3 ? 3 : (v.i == 4 ? 4 : 1))));"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lucky_tumble",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/lucky_tumble"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.31},
            "minecraft:emitter_rate_steady": {"spawn_rate": 40, "max_particles": 14},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "2.8 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.cx + v.s * v.nx", "0.015 + v.cy + v.s * v.ny", "v.s * v.nz"],
                "rotation": "-v.nz * v.roll * 90",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {"mode": "custom", "custom_direction": ["v.nx", "v.ny", "v.nz"]},
                "uv": {
                    "texture_width": 16, "texture_height": 16 * COUNT,
                    "uv": [0, "16 * v.tile"], "uv_size": [16, 16],
                },
            },
        },
    },
}
