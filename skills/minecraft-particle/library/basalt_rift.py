"""Five basalt columns split the ground ahead of the caster. Spawn at the feet and set variable.yaw."""
from pixels import sprite, strip

PREVIEW = {"focus_z": 2.45, "every": 4.1, "width": 3.65, "height": 3.65, "floor": 0.0}
SECONDS = 8.20

COUNT = 4
PALETTE = {"k": "221d30", "d": "373044", "s": "504963", "m": "69657b", "w": "a19eb0",
           "r": "b44026", "o": "ff7a21", "y": "ffdf65"}


def texture():
    frames = []
    for shift in range(3):
        wall = []
        for y in range(48):
            row = []
            for x in range(8):
                c = "d" if x in (0, 7) else "s" if x in (1, 2, 5) else "m"
                if (x*5 + y//3 + shift) % 8 == 0:
                    c = "d"
                if y < 2:
                    c = "w" if y == 0 else "m"
                if y > 7 + shift*3 and x == (2 + (y//(3+shift)+shift) % 3 + (y//2)%2):
                    c = "r" if y < 15 else "o" if y < 27 or y%4 else "y"
                if y in (16+shift*4, 29-shift*2, 40+shift) and x < 4:
                    c = "o"
                row.append(c)
            wall.append(row)
        colors = dict(PALETTE)
        if shift == 1:
            colors.update(m="534b65", s="40394c", d="2a2639")
        if shift == 2:
            colors.update(m="706b82", s="635e77")
        frames.append(sprite(wall, colors))
    cap = []
    for y in range(48):
        row = []
        for x in range(16):
            u, v = abs(x-7.5), abs(y-7.5)
            d = max(u/8, (u+2*v)/16)
            row.append("." if d > 1.01 else "w" if d > 0.83 else "s" if 0.55 < d < 0.72 else "m")
        cap.append(row)
    frames.append(sprite(cap, PALETTE))
    return strip(frames, 16, 48)


UPDATE = (
    "v.birth = 3.9 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.i = Math.clamp(Math.floor(v.birth * 20 - 0.001), 0, 34);"
    "v.col = Math.floor(v.i / 7);"
    "v.side = Math.mod(v.i, 7);"
    "v.cap = v.side == 6;"
    "v.yaw0 = v.yaw??0;"
    "v.forward = 1.65 + v.col * 0.57;"
    "v.offset = (Math.mod(v.col, 2) - 0.5) * 0.42;"
    "v.a = 90 + v.yaw0 + 60 * v.side;"
    "v.age = v.t - 0.39 - v.col * 0.36;"
    "v.rise = Math.clamp(v.age * 3.6, 0, 1);"
    "v.fall = Math.clamp((3.88 - v.t - (4 - v.col) * 0.13) * 2.8, 0, 1);"
    "v.rows = Math.floor((25 + (2 - Math.abs(v.col - 2)) * 10) * Math.sin(90 * v.rise) * v.fall);"
    "v.h = v.rows * 0.02;"
    "v.show = v.rows > 0 ? 1 : 0;"
    "v.nx = v.cap ? 0 : Math.cos(v.a);"
    "v.ny = v.cap ? -1 : 0;"
    "v.nz = v.cap ? 0 : Math.sin(v.a);"
    "v.tile = v.cap ? 3 : Math.mod(v.side + v.col, 3);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:basalt_rift",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/basalt_rift"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 1.76},
            "minecraft:emitter_rate_steady": {"spawn_rate": 40, "max_particles": 72},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.9 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["-v.forward*Math.sin(v.yaw0) - v.offset*Math.cos(v.yaw0) + v.nx * 0.27713", "0.008 + v.h * (v.cap ? 2 : 1)", "v.forward*Math.cos(v.yaw0) - v.offset*Math.sin(v.yaw0) + v.nz * 0.27713"],
                "rotation": "0",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.cap ? 0.27713 * v.show : 0.16 * v.show", "v.cap ? 0.32 * v.show : v.h"],
                "facing_camera_mode": "direction_z",
                "direction": {"mode": "custom", "custom_direction": ["v.nx", "v.ny", "v.nz"]},
                "uv": {
                    "texture_width": 16, "texture_height": 48 * COUNT,
                    "uv": [0, "48 * v.tile"], "uv_size": ["v.cap ? 16 : 8", "v.cap ? 16 : Math.max(1, v.rows)"],
                },
            },
        },
    },
}
