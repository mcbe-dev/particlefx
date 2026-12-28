"""Twin cuts cross ahead of the wielder, cold steel followed by a gold riposte. Set variable.yaw at the feet."""
import math

from pixels import sprite, strip

TAGS = ["trail", "burst"]
PREVIEW = {"every": 1.18, "width": 4.55, "height": 3.45, "floor": 0, "body": True}
SECONDS = 3.54
SIDE = 36
PALETTE = {"w": "faffef", "a": "90fbfc", "b": "41a3cd", "d": "264980", "y": "ffda61", "o": "ee8628", "r": "b9432c"}

def texture():
    frames = []
    for second in (False, True):
        for tick in range(11):
            rows = [["."] * SIDE for _ in range(SIDE)]
            for j in range(32):
                head, tail = tick*9, (tick-5)*7
                if not tail <= j < head:
                    continue
                curve = math.sin(j * math.pi / 31)
                mid = 2 + j + round(4*curve)
                y = 5 + round(0.80*j)
                width = min(3.6*curve, (j-tail)*0.43, (head-j)*0.55)
                for k in range(-5, 6):
                    x = mid + k
                    if not 0 <= x < SIDE:
                        continue
                    color = "."
                    if abs(k) <= width:
                        color = "w" if k == 0 or k == 1 else ("y" if second else "a") if k > 0 else ("o" if second else "b")
                    elif k == -5 and width > 2:
                        color = "r" if second else "d"
                    if color != ".":
                        rows[y][35-x if second else x] = color
            frames.extend([sprite(rows, PALETTE), sprite([r[::-1] for r in rows], PALETTE)])
    frames.append(sprite([""]*16 + [".................y", "................ywy", ".................o"], PALETTE))
    return strip(frames, SIDE, SIDE)


UPDATE = (
    "v.birth = 1.06 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.i = Math.max(0, Math.floor(v.birth * 30 - 0.001));"
    "v.a = 90 + (v.yaw ?? 0);"
    "v.stroke = v.i < 4;"
    "v.back = Math.mod(v.i, 2);"
    "v.sign = 1 - 2*v.back;"
    "v.second = v.i >= 2;"
    "v.age = v.t - (v.second ? 0.177 : 0.055);"
    "v.p = Math.clamp(v.age / 0.23, 0, 1);"
    "v.u = Math.clamp((v.t - 0.35 - v.particle_random_2*0.15)/0.41,0,1);"
    "v.ray = 360*v.particle_random_1;"
    "v.x = v.stroke ? 1.28 + 0.37*v.p + (v.second ? 0.11 : 0) : 1.59 + v.u*(v.particle_random_3 - 0.24);"
    "v.z = v.stroke ? (v.second ? -1 : 1)*(0.18 - 0.23*v.p) : v.u*Math.cos(v.ray);"
    "v.y = v.stroke ? 1.47 - 0.11*v.p : 1.4 + 0.84*v.u*Math.sin(v.ray) - 0.49*v.u*v.u;"
    "v.s = v.stroke ? (v.age > 0 && v.age < 0.56 ? 1.08 : 0) : 0.94*Math.sin(v.u*180);"
    "v.x = v.x * .59;"
    "v.y = 1.68 + (v.y - 1.68) * .59;"
    "v.z = v.z * .59;"
    "v.s = v.s * .59;"
    "v.tile = v.stroke ? (v.second ? 22 : 0) + 2*Math.clamp(Math.floor(v.age*20),0,10) + v.back : 44;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cross_fang",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/cross_fang"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.48},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 30},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.06 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.x * Math.cos(v.a) - v.z * Math.sin(v.a)", "v.y", "v.x * Math.sin(v.a) + v.z * Math.cos(v.a)"],
                "rotation": "v.stroke ? 0 : v.u * 180",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.stroke ? v.sign*Math.cos(v.a) : Math.cos(v.ray+v.a-90)", "v.stroke ? 0.36*v.sign : 0.4", "v.stroke ? v.sign*Math.sin(v.a) : Math.sin(v.ray+v.a-90)"],
                },
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 45,
                    "uv": [0, "36 * v.tile"], "uv_size": [SIDE, SIDE],
                },
            },
        },
    },
}
