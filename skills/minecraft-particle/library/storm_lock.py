"""Storm lock: a cube of crackling lightning rises around the target and grounds itself."""
import random

from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 3.96, "height": 3.96, "floor": 0.0, "body": True}
SECONDS = 6.8
SLOTS, RATE = 12, 24
WIDTH = HEIGHT = 72
FRAMES = range(10)
PALETTE = {"w": "f3ffff", "c": "61efff", "b": "3577ff", "p": "5342dc"}


def bolt(seed):
    rng = random.Random(seed + 128)
    rows = [["."] * WIDTH for _ in range(HEIGHT)]
    for edge in range(4):
        # Rotate the canvas to draw each energized rail in local coordinates.
        rows = [list(row) for row in zip(*rows[::-1])]
        y = 1
        for x in range(WIDTH):
            if x % 5 == 0:
                target = rng.choice([0, 1, 2, 4, 6])
            y += max(-1, min(1, target - y))
            rows[0][x] = "b"
            rows[y+1][x] = "c"
            rows[y][x] = "w"
            if x in (13, 48):
                a = x
                for j in range(1, rng.randint(10, 22)):
                    a += rng.choice([-1, 0, 1, 1])
                    rows[y+j][a] = "c" if j < 8 else "b"
                    if j == 6:
                        for k in range(1, 6):
                            rows[y+j+k][a-k] = "p"
            if rng.random() < 0.07:
                rows[y+rng.randint(4, 12)][x] = "c"
    for x in range(7):
        for y in range(7):
            for a in (x, 71-x):
                for b in (y, 71-y):
                    if x + y < 7:
                        rows[b][a] = "w" if x+y < 4 else "c"
    return sprite(rows, PALETTE)


def texture():
    return strip([bolt(seed) for seed in FRAMES], WIDTH, HEIGHT)


# Recover a shared clock and a stable slot from each particle's birth time.
UPDATE = (
    "v.birth = 3.2 - v.particle_lifetime;"
    "v.clock = v.birth + v.particle_age;"
    f"v.slot = Math.clamp(Math.floor(v.birth * {RATE} - 0.001), 0, {SLOTS - 1});"
    "v.i = Math.floor(v.slot / 2);"
    "v.cap = v.i >= 4;"
    "v.angle = v.i * 90;"
    "v.rise = Math.sin(90 * Math.clamp((v.clock - 0.52) * 2.5, 0, 1));"
    "v.height = 0.96 * v.rise * Math.clamp((3.13 - v.clock) * 2.8, 0, 1);"
    "v.span = 0.96 * Math.clamp(Math.min(v.clock - 0.44, 3.2 - v.clock) * 8, 0, 1);"
    "v.radius = v.cap ? 0 : v.span;"
    "v.frame = Math.mod(Math.floor(v.clock * 10) + v.i * 3, 10);"
    "v.face = Math.mod(v.slot, 2) == 0 ? 1 : -1;"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:storm_lock",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/storm_lock"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": SLOTS / RATE},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE * 2, "max_particles": SLOTS * 2},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.radius * Math.cos(v.angle)", "0.035 + (v.cap ? (v.i == 4 ? 2 : 0) : 1) * v.height",
                                      "v.radius * Math.sin(v.angle)"],
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.span", "v.cap ? v.span : v.height"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.cap ? 0 : v.face * Math.cos(v.angle)", "v.cap ? v.face : 0", "v.cap ? 0 : v.face * Math.sin(v.angle)"],
                },
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * len(FRAMES),
                    "uv": [0, "72 * v.frame"], "uv_size": [WIDTH, HEIGHT],
                },
            },
        },
    },
}
