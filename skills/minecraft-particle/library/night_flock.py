"""Night flock: a spiral of chestnut bats engulfs the player before breaking away in all directions."""
from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 2.8, "height": 2.8, "floor": 0.0, "body": True}
SECONDS = 6.8
SLOTS, RATE = 16, 16

WINGS = [
    ["..mm...", ".mhhm..", ".mtthm.", ".mttthm", ".mmtmtm", "..mtmtm", "..m.mmm", "......m"],
    [".......", ".......", ".......", "..mhhmm", ".mhttth", "mmttmtt", "mttmtmt", "m.mm.mm", "......m"],
    [".......", ".......", ".......", ".......", ".......", ".....mh", "....mht", "...mhtt", "...mtmt", "..mtm.m", "..mm...", "..m...."],
]
BODY = """
......
......
hm..mh
htmmth
.mhhm.
mhhhhm
mwmmwm
.mttm.
.mhhm.
..mm..
......
......
""".split()
PALETTE = {"m": "231b20", "t": "463235", "h": "805d48", "w": "ffe4ad"}
WIDTH, HEIGHT = 20, 12
FRAMES = [0, 1, 2, 1]


def texture():
    frames = []
    for pose in FRAMES:
        wing = WINGS[pose] + ["........"] * (HEIGHT - len(WINGS[pose]))
        frames.append(sprite([a + b + a[::-1] for a, b in zip(wing, BODY)], PALETTE))
    return strip(frames, WIDTH, HEIGHT)


# Recover a shared clock and a stable slot from each particle's birth time.
UPDATE = (
    "v.birth = 3.2 - v.particle_lifetime;"
    "v.clock = v.birth + v.particle_age;"
    f"v.slot = Math.clamp(Math.floor(v.birth * {RATE} - 0.001), 0, {SLOTS - 1});"
    "v.t = Math.max(0, v.clock - v.slot / 16);"
    "v.grow = Math.clamp(v.t * 4, 0, 1);"
    "v.flee = Math.clamp((v.clock - 2.03 - 0.021 * v.slot) * 1.57, 0, 1);"
    "v.seed = v.slot * 137.51 + v.emitter_random_2 * 130;"
    "v.angle = v.emitter_random_1 * 360 + v.seed + (192 + 26 * Math.sin(v.seed)) * Math.min(v.t, 1.85);"
    "v.radius = 0.48 + 0.24 * v.grow + 0.138 * Math.cos(v.seed + v.t * 236) + v.flee * v.flee * 1.08;"
    "v.y = 0.15 + Math.min(1, v.t) * (0.33 + 0.074 * Math.mod(v.slot * 7, 16)) + 0.11 * Math.sin(v.seed + v.t * 512);"
    "v.size = v.grow * (1 - v.flee * v.flee) * (0.88 + 0.24 * Math.cos(v.seed));"
    "v.flap = Math.mod(Math.floor(v.t * (15 + 3 * Math.cos(v.seed)) + v.slot), 4);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:night_flock",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/night_flock"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": SLOTS / RATE},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE * 2, "max_particles": SLOTS * 2},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.radius * Math.cos(v.angle)", "v.y + v.flee * (0.6 + 0.34 * Math.cos(v.seed))",
                                      "v.radius * Math.sin(v.angle)"],
                "rotation": "31 * Math.sin(v.seed + v.t * 315)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["0.233 * v.size", "0.14 * v.size"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * len(FRAMES),
                    "uv": [0, "12 * v.flap"], "uv_size": [WIDTH, HEIGHT],
                },
            },
        },
    },
}
