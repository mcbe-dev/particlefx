"""Overhead axe swing with a copper edge. Spawn at the wielder feet with variable.yaw."""
import math

from pixels import sprite, strip

TAGS = ["trail", "burst"]
PREVIEW = {"every": 1.2, "width": 5.3, "height": 3.9, "floor": 0, "body": True, "variables": {"yaw": -65}}
SECONDS = 3.6
SIDE = 48
PALETTE = {"w": "fff4b0", "y": "ffbf49", "o": "e96321", "r": "963526", "d": "5a3536"}

def texture():
    frames = []
    for tick in range(14):
        rows = [["."] * SIDE for _ in range(SIDE)]
        for y in range(SIDE):
            for x in range(SIDE):
                dx, dy = x - 17, 24 - y
                angle = 90 - math.degrees(math.atan2(dy, dx))
                edge = 21 - math.hypot(dx, dy)
                head = min(133, 12 + 15*tick)
                tail = max(0, (tick-5)*16)
                if tail < angle < head:
                    length = min(1, (angle-tail)/40, (head-angle)/12)
                    if 0 <= edge < 7 * length:
                        rows[y][x] = "w" if edge < 1.5 else "y" if edge < 3 else "o" if edge < 5 else "r"
                    elif 8 < edge < 8 + length*2:
                        rows[y][x] = "o"
        frames.extend([sprite(rows, PALETTE),sprite([r[::-1] for r in rows], PALETTE)])
    frames.append(sprite([""]*22 + [".......................yy", "......................ywo", "......................or"], PALETTE))
    return strip(frames, SIDE, SIDE)


UPDATE = (
    "v.birth = 1.08 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.i = Math.max(0, Math.floor(v.birth * 30 - 0.001));"
    "v.a = 90 + (v.yaw ?? 0);"
    "v.main = v.i < 2;"
    "v.sign = 1 - 2 * v.i;"
    "v.dir = v.a;"
    "v.ray = 360 * v.particle_random_1;"
    "v.u = Math.clamp((v.t - 0.47 - v.particle_random_2 * 0.10) / 0.49, 0, 1);"
    "v.x = v.main ? 0.57 : 1.48 + 0.79 * Math.cos(v.ray) * v.u;"
    "v.z = 0.23 + (v.main ? 0 : 0.86 * Math.sin(v.ray) * v.u);"
    "v.y = v.main ? 1.11 : 0.04 + (1.3 + 3.1 * v.particle_random_4) * v.u * (1-v.u);"
    "v.s = v.main ? (v.t > 0.13 && v.t < 0.70 ? 1.80 : 0) : 0.96 * Math.sin(180 * v.u);"
    "v.tile = v.main ? 2 * Math.clamp(Math.floor((v.t - 0.13)*24),0,13) + v.i : 28;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:axe_cleave",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/axe_cleave"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.53},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 33},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.08 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.x * Math.cos(v.a) - v.z * Math.sin(v.a)", "v.y", "v.x * Math.sin(v.a) + v.z * Math.cos(v.a)"],
                "rotation": "v.main ? 0 : v.ray + 160*v.u",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.main ? -v.sign*Math.sin(v.dir) : Math.cos(v.ray)", "v.main ? v.sign*(-0.235) : 0.62", "v.main ? v.sign*Math.cos(v.dir) : Math.sin(v.ray)"],
                },
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 29,
                    "uv": [0, "48 * v.tile"], "uv_size": [SIDE, SIDE],
                },
            },
        },
    },
}
