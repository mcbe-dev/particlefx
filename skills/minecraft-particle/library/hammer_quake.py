"""Hammer impact. A broken shock front and stone chips erupt ahead of the feet. Set variable.yaw."""
import math

from pixels import sprite, strip

TAGS = ["burst", "structure"]
PREVIEW = {"every": 1.44, "width": 6.35, "height": 3.7, "floor": 0, "body": True, "variables": {"yaw": -65}}
SECONDS = 4.32
SIDE = 48
PALETTE = {"w": "fff0ba", "y": "e9b45d", "o": "c37337", "r": "7a4238", "d": "42343d", "a": "ad9683", "b": "786764"}

def texture():
    frames = []
    for tick in range(13):
        rows = [["."]*SIDE for _ in range(SIDE)]
        for x in range(SIDE):
            for y in range(SIDE):
                dx, dz = x - 23.5, y - 23.5
                r = math.hypot(dx, dz)
                angle = math.degrees(math.atan2(dx,dz))
                noise = (int(angle//10)*7) % 5
                delta = tick*2.35 - r - noise*0.44
                if 0 <= delta < 4 and r < 22 and (noise or tick < 6):
                    rows[y][x] = "w" if delta < 1.5 else "y" if delta < 3 else "o"
                elif 0 < delta and r < 16 - noise and abs((angle + 8*math.sin(r)) % 45 - 22) * r < 37 and tick < 11:
                    rows[y][x] = "y" if delta < 7 else "r"
                elif tick < 3 and r < 5:
                    rows[y][x] = "w"
        frames.append(sprite(rows, PALETTE))
    for art in ([".aaa.", "aabbd", "abbbd", "dbbdd", ".ddd."], ["..w", ".wy", "yo"]):
        frames.append(sprite([""]*22 + ["."*22+r for r in art], PALETTE))
    return strip(frames, SIDE, SIDE)


UPDATE = (
    "v.birth = 1.32 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.i = Math.max(0, Math.floor(v.birth * 30 - 0.001));"
    "v.a = 90 + (v.yaw ?? 0);"
    "v.floor = v.i < 2;"
    "v.u = Math.clamp((v.t - 0.12 - v.birth * 0.72) / 0.71, 0, 1);"
    "v.ray = v.particle_random_1 * 360;"
    "v.r = v.floor ? 0 : (1 - (1-v.u)*(1-v.u)) * (0.4 + v.particle_random_3 * 0.74);"
    "v.x = 1.45 + v.r * Math.cos(v.ray);"
    "v.z = v.r * Math.sin(v.ray);"
    "v.y = v.floor ? 0.029 : 0.06 + (1.1 + 4.3 * v.particle_random_2) * v.u * (1 - v.u);"
    "v.s = v.floor ? (v.t > 0.15 && v.t < 0.85 ? 1.48 : 0) : (0.65 + 0.90 * v.particle_random_4) * Math.clamp(Math.min(v.u*8,(1-v.u)*4),0,1);"
    "v.tile = v.floor ? Math.clamp(Math.floor((v.t-0.15)*19),0,12) : (v.particle_random_3 < 0.61 ? 13 : 14);"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hammer_quake",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/hammer_quake"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.42},
            "minecraft:emitter_rate_steady": {"spawn_rate": 108, "max_particles": 47},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.32 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.x * Math.cos(v.a) - v.z * Math.sin(v.a)", "v.y", "v.x * Math.sin(v.a) + v.z * Math.cos(v.a)"],
                "rotation": "v.floor ? v.a : v.ray + 220 * v.u",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.floor ? 0 : Math.cos(v.ray)", "v.floor ? 1 : 0.65", "v.floor ? 0 : Math.sin(v.ray)"],
                },
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 15,
                    "uv": [0, "48 * v.tile"], "uv_size": [SIDE, SIDE],
                },
            },
        },
    },
}
