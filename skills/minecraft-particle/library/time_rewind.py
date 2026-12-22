"""Time reversal. A brass hourglass pulls its sand and scattered grains back upward."""
from pixels import sprite, strip

TAGS = ["magic", "icon", "orbit"]
PREVIEW = {"every": 2.16, "width": 3.35, "height": 3.4, "floor": 0}
SECONDS = 6.48
SIDE = 20
PALETTE = {"k": "37273c", "b": "83452b", "o": "bd762e", "y": "f0bc55", "w": "fff4ac", "d": "205569", "a": "53a9a8", "h": "b5f8e2", "t": "39485b"}

GLASS = """
...kkkkkkkkkkkkkk...
..kywwyyyyyyyyyyok..
..kobbbbbbbbbbbbok..
...kodhhaaaaaddok...
...kbtahhhhhhatbk...
...kotda....adtok...
...kot.da..ad.tok...
...kot..daah..tok...
...kot...dh...tok...
...kot...ad...tok...
...kot...ad...tok...
...kot..dhad..tok...
...kot.dh..ad.tok...
...kotdh....adtok...
...koth......htok...
...kodhhaaaaaddok...
..kywwyyyyyyyyyyok..
..kobbbbbbbbbbbbok..
...kkkkkkkkkkkkkk...
""".split()


def texture():
    frames = []
    for tick in range(9):
        rows = list(map(list, GLASS))
        for y in range(5, 15):
            for x in range(6, 14):
                if rows[y][x] != ".":
                    continue
                if abs(x - 9.5) < abs(y - 9.5) - 1:
                    if (y < 9 and y >= 8 - tick * 0.42) or (y > 10 and y >= 11 + tick * 0.5):
                        rows[y][x] = "y" if (x+y)%3 else "w"
        if 0 < tick < 8:
            for y in range(7, 14):
                rows[y][9 + tick % 2] = "w" if y % 2 else "o"
        frames.append(sprite(rows, PALETTE))
    frames.append(sprite([""]*9 + [".........wy", ".........yo"], PALETTE))
    frames.append(sprite([""]*8 + [".........h", "........hwh", ".........a"], PALETTE))
    return strip(frames, SIDE, SIDE)


UPDATE = (
    "v.birth = 2.04 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.glass = v.birth <= 0.06;"
    "v.u = Math.clamp((v.t - 0.48 - 0.52 * v.particle_random_1) / 0.92, 0, 1);"
    "v.a = 360 * v.particle_random_2 - 224 * v.u;"
    "v.r = v.glass ? 0 : (0.85 + 0.57 * v.particle_random_3) * (1 - v.u * v.u);"
    "v.y = v.glass ? 1.3 : 0.09 + v.u * (2.7 - 1.31 * v.u) + 0.49 * v.particle_random_4 * Math.sin(v.u * 180);"
    "v.s = v.glass ? 0.71 * Math.clamp(Math.min((v.t - 0.07)*5, (2.02-v.t)*5), 0, 1) : 0.35 * Math.clamp(Math.min(v.particle_age * 7, (1-v.u)*4), 0, 1);"
    "v.tile = v.glass ? Math.clamp(Math.floor((v.t - 0.57) * 7), 0, 8) : (v.particle_random_4 > 0.55 ? 9 : 10);"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:time_rewind",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/time_rewind"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.52},
            "minecraft:emitter_rate_steady": {"spawn_rate": 96, "max_particles": 51},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "2.04 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r*Math.cos(v.a)", "v.y", "v.r*Math.sin(v.a)"],
                "rotation": "v.glass ? 6 * Math.sin(180*v.t) : v.a",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 11,
                    "uv": [0, "20 * v.tile"], "uv_size": [SIDE, SIDE],
                },
            },
        },
    },
}
