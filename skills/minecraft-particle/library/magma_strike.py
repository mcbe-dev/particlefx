"""Fireball landing: glowing chunks arc out of a hot fracture and cool to basalt."""
from pixels import rgb, sprite, strip

PREVIEW = {"every": 1.8, "width": 3.0, "height": 3.0, "floor": 0.0}
SECONDS = 3.60

STEPS = 10
COUNT = 3 + 3 * STEPS
PALETTE = {"w": "fff6a2", "y": "ffbf29", "o": "fa5818", "r": "a3321f", "b": "512832", "d": "2b1a25"}


def texture():
    rock = ["..yyyy..", ".ywwwyo.", "oyyoyyoo", "ooryyoro", "broorrob", "bbrorbbr", ".dbbbbd.", "..dddd.."]
    hot = sprite(rock, PALETTE)
    cold = sprite(rock, dict(PALETTE, w="ff8124", y="a33122", o="632737", r="422b37"))
    flare = sprite(["...w....", "..ywy...", ".oywyo..", "..oyo...", "...o...."], PALETTE)
    frames = [{(x+12, y+12): c for (x, y), c in art.items()} for art in (hot, cold, flare)]
    # Each pixel stays at its impact coordinate. Distance along a branch sets
    # when it ignites, cools and finally breaks away.
    cracks = {}

    def mark(x, y, step, core):
        if (x, y) not in cracks or step < cracks[x, y][0]:
            cracks[x, y] = (step, core)

    for y in range(-4, 5):
        for x in range(-4, 5):
            d = abs(x) + abs(y)
            if d <= 4 + (x*y) % 2:
                mark(16+x, 16+y, d // 2, d < 3)
    for ray, (dx, dy) in enumerate(((1, 0), (0, 1), (-1, 0), (0, -1))):
        for diagonal in (0, 1):
            length = (15, 12, 14, 13)[ray] - diagonal * 3
            offset = 0
            for k in range(1, length+1):
                offset += (0, 1, 0, -1, -1, 0, 1)[(k + 2*ray + diagonal) % 7]
                side = offset + diagonal * (k - k//4)
                x, y = 16 + dx*k - dy*side, 16 + dy*k + dx*side
                step = min(9, (k + diagonal * 2 + ray % 2) * 3 // 5)
                mark(x, y, step, True)
                if k < length-3:
                    mark(x-dy, y+dx, min(9, step+1), False)
                if k in (5, 9) and not diagonal:
                    for n in range(1, 5):
                        mark(x + dx*(n//2) + dy*n, y + dy*(n//2) - dx*n, min(9, step+n), False)

    for tick in range(3 * STEPS):
        frame = {}
        for pos, (start, core) in cracks.items():
            age = tick - start
            if not 0 <= age < 2 * STEPS:
                continue
            if age < 2:
                shade = "w" if core else "y"
            elif age < STEPS:
                shade = "y" if core else "o"
            elif age < STEPS + 4:
                shade = "o" if core else "r"
            else:
                shade = "d" if core else "b"
            frame[pos] = rgb(PALETTE[shade])
        frames.append(frame)
    return strip(frames, 32, 32)


UPDATE = (
    "v.birth = 1.5 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.ground = v.birth < 0.07;"
    "v.spark = v.particle_random_1 < 0.56;"
    "v.a = v.particle_random_2 * 360;"
    "v.flight = 0.46 + v.particle_random_3 * 0.53;"
    "v.f = Math.clamp(v.particle_age / v.flight, 0, 1);"
    "v.r = v.ground ? 0 : (0.48 + 0.84 * v.particle_random_4) * v.f;"
    "v.y = v.ground ? 0.015 : 0.09 + 6 * v.flight * v.flight * v.f * (1 - v.f);"
    "v.tick = Math.clamp(Math.floor((v.t - 0.03) * 20), 0, 29);"
    "v.s = v.ground ? 1 : (0.25 + 0.23 * v.particle_random_1) * Math.clamp((1 - v.f) * 4, 0, 1);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:magma_strike",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/magma_strike"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.24},
            "minecraft:emitter_rate_steady": {"spawn_rate": 150, "max_particles": 40},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.5 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r * Math.cos(v.a)", "v.y", "v.r * Math.sin(v.a)"],
                "rotation": "v.ground ? 0 : v.a + v.particle_age * 420",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {"mode": "custom", "custom_direction": ["v.ground ? 0 : Math.cos(v.a + 35)", "v.ground ? -1 : 0.72", "v.ground ? 0 : Math.sin(v.a + 35)"]},
                "uv": {
                    "texture_width": 32, "texture_height": 32 * COUNT,
                    "uv": [0, "32 * (v.ground ? 3 + v.tick : (v.spark ? 2 : (v.f < 0.58 ? 0 : 1)))"], "uv_size": [32, 32],
                },
            },
        },
    },
}
