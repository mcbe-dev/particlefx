"""Sword sweep: a hooked white edge carves a turquoise wake and sheds sparks at the tip."""
import math

from pixels import sprite, strip

PREVIEW = {"every": 0.9, "width": 3.7, "height": 3.7, "floor": 0, "body": True}
SECONDS = 2.70

COUNT = 16
SIDE = 48
PALETTE = {"w": "f5ffff", "a": "a0fffb", "b": "3cdbdf", "d": "3585ae"}


def texture():
    frames = []
    center = (SIDE - 1) / 2
    for tick in range(COUNT):
        rows = [["."] * SIDE for _ in range(SIDE)]
        head = min(86, -84 + tick * 26)
        tail = max(-84, -84 + (tick - 5) * 20)
        for y in range(SIDE):
            for x in range(SIDE):
                dx, dz = x - center, y - center
                angle = math.degrees(math.atan2(dx, dz))
                if not tail < angle < head:
                    continue
                taper = min(1, (head-angle)/32, (angle-tail)/44)
                edge = 19 + tick * 0.16 - math.hypot(dx, dz)
                if 0 <= edge < taper * 5.5:
                    rows[y][x] = "w" if edge < 2 else "a" if edge < 3.5 else "b"
                elif 7 < edge < 7 + taper * 1.6 and -55 < angle < 70:
                    rows[y][x] = "b" if tick < 8 else "d"
                elif -2 < edge < -1 and -72 < angle < -8 and tick < 8:
                    rows[y][x] = "a"
        frame = sprite(rows, PALETTE)
        # Opposite normals reverse the horizontal texture axis.
        frames.append(frame)
        frames.append({(SIDE - 1 - x, y): color for (x, y), color in frame.items()})
    for dot in (["..a..", "..w..", "awwwa", "..w..", "..a.."], ["wa", "ab"]):
        frames.append({(x+22, y+22): c for (x, y), c in sprite(dot, PALETTE).items()})
    return strip(frames, SIDE, SIDE)


# Spawn at the wielder's feet. Optional variable.yaw is Bedrock yaw in degrees.
# The paired faces follow the same swing clock. The edge is pitched
# down and across the body to stay legible from sword height.
UPDATE = (
    "v.birth = 0.69 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age - 0.1;"
    "v.yaw_deg = v.yaw ?? 0;"
    "v.blade = v.birth <= 0.1001;"
    "v.back = v.birth > 0.0501;"
    "v.sign = v.back ? -1 : 1;"
    "v.tick = Math.clamp(Math.floor(v.t * 30), 0, 15);"
    "v.age = v.particle_age;"
    "v.arc = Math.clamp((v.birth - 0.11) * 715 - 78, -78, 82);"
    "v.angle = v.arc - v.yaw_deg;"
    "v.radius = v.blade ? 0 : 1.31 + v.age * (0.48 + v.particle_random_1);"
    "v.y = 1.52 - v.t * 0.24;"
    "v.dy = -0.42 * Math.sin(v.arc + 46) + (v.particle_random_2 - 0.5) * v.age * 2.6;"
    "v.s = v.blade ? (v.t > 0 ? 1.65 : 0) : Math.clamp(1 - v.age * 3.2, 0, 1);"
    "v.tilt = (46 - v.yaw_deg);"
    "v.tile = v.blade ? v.tick * 2 + v.back : (v.age < 0.09 ? 32 : 33);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:gale_cut",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/gale_cut"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.35},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 22},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "0.69 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    "v.radius * Math.sin(v.angle)", "v.blade ? v.y : v.y + v.dy",
                    "v.radius * Math.cos(v.angle)",
                ],
                "rotation": "v.blade ? -46 * v.sign : 0",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "v.blade ? v.sign * 0.32 * Math.sin(v.tilt) : Math.sin(v.angle)",
                        "v.blade ? v.sign : 0.65",
                        "v.blade ? v.sign * 0.32 * Math.cos(v.tilt) : Math.cos(v.angle)",
                    ],
                },
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * (COUNT * 2 + 2),
                    "uv": [0, "48 * v.tile"], "uv_size": [SIDE, SIDE],
                },
            },
        },
    },
}
