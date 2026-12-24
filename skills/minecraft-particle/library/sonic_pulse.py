"""Three expanding wavefronts launch forward from the caster. Spawn at the feet and set variable.yaw."""
import math

from pixels import sprite, strip

TAGS = ["trail", "burst", "glow"]
TECHNIQUE = "path"
PREVIEW = {"focus_z": 2.25, "every": 1.65, "width": 4.95, "height": 3.8, "floor": 0}
SECONDS = 4.95
SIDE = 36
PALETTE = {"w": "fff4ff", "p": "ffafff", "v": "bf71ff", "d": "7453eb"}


def texture():
    frames = []
    for tick in range(6):
        rows = []
        for y in range(SIDE):
            row = ""
            for x in range(SIDE):
                dx, dy = x - 17.5, y - 17.5
                r = math.hypot(dx, dy)
                arc = abs(math.degrees(math.atan2(dx, dy)) % 60 - 30)
                c = "."
                if 11.5 < r <= 15.5 and arc >= max(0, tick - 1) * 4:
                    c = "w" if r > 14 else "p" if r > 13 else "v"
                elif 8.5 < r < 10 and arc < 18 - 3 * tick:
                    c = "d"
                elif 15.5 < r < 17.5 and arc >= 26 and tick < 4:
                    c = "p"
                row += c
            rows.append(row)
        frames.append(sprite(rows, PALETTE))
    for rows in (["...pp...", "..pwwp..", ".pwwwwp.", "pwwwwwwp", "pwwwwwwp", ".pwwwwp.", "..pwwp..", "...pp..."],
                 ["", "", "...pp...", "..pwwv..", "..vwwd..", "...dd..."]):
        frames.append(sprite(rows, PALETTE))
    return strip(frames, SIDE, SIDE)


# Paired faces share one clock. The default heading is measured from +X toward +Z.
UPDATE = (
    "v.birth = 1.52 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age - 0.22;"
    "v.i = Math.max(0, Math.floor(30 * v.birth - 0.001));"
    "v.ring = v.i < 6;"
    "v.sign = 1 - 2 * Math.mod(v.i, 2);"
    "v.delay = v.ring ? 0.16 * Math.floor(v.i / 2) : 0.24 * v.particle_random_2;"
    "v.u = Math.clamp((v.t - v.delay) / 0.85, 0, 1);"
    "v.a = v.bearing ?? (v.heading ?? (90 + (v.yaw??0)));"
    "v.arc = 360 * v.particle_random_1;"
    "v.r = v.ring ? 0 : (0.08 + 0.38 * v.particle_random_4) * Math.sin(180 * v.u);"
    "v.along = (v.linked??0) ? v.distance*v.u : 1.05 + 3.6 * v.u;"
    "v.across = v.r * Math.cos(v.arc);"
    "v.y = ((v.linked??0) ? v.dy*v.u : 1.43) + v.r * Math.sin(v.arc);"
    "v.s = v.ring ? (0.28 + 1.22 * v.u) * Math.clamp(Math.min(v.u * 10, (1 - v.u) * 5), 0, 1) : (0.08 + 0.13 * v.particle_random_3) * Math.sin(180 * v.u);"
    "v.tile = v.ring ? Math.min(5, Math.floor(6 * v.u)) : (v.particle_random_3 > 0.78 ? 6 : 7);"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sonic_pulse",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/sonic_pulse"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.65},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 40},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.52 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.along * Math.cos(v.a) - v.across * Math.sin(v.a)", "v.y", "v.along * Math.sin(v.a) + v.across * Math.cos(v.a)"],
                "rotation": "v.ring ? v.sign * v.u * 50 : v.arc",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.ring ? v.sign * Math.cos(v.a) : Math.cos(v.arc)", "v.ring ? 0 : 0.6", "v.ring ? v.sign * Math.sin(v.a) : Math.sin(v.arc)"],
                },
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 8,
                    "uv": [0, "36 * v.tile"], "uv_size": ["v.ring ? 36 : 8", "v.ring ? 36 : 8"],
                },
            },
        },
    },
}
