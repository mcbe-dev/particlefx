"""A silver trout leaps at a dipping float, trailing two sprays of water."""
from pixels import sprite, strip

PREVIEW = {"every": 2.5, "width": 2.8, "height": 2.8, "floor": 0.0}
SECONDS = 5.00

COUNT = 7
PALETTE = {"k": "213442", "d": "246875", "b": "3caca2", "a": "90e3cc",
           "w": "f1ffef", "r": "e54c39", "o": "f89959", "c": "5ddcff", "s": "2588da"}


def texture():
    trout = """
................
................
.......ddd......
......dbbbd.....
dd...dddddddk...
dbd.dbabbdbbbdk.
.dbdbaabaaabwbk.
..dbbooooorwkak.
..dakwwwwwaaawk.
.dadkawwwddwwk..
dad..kkkadkkk...
dd......d.......
................
................
................
................
""".split()
    swim = trout.copy()
    for i in range(3, 12):
        swim[i] = "..." + trout[i][3:]
    for y, row in enumerate(["dd.", "dbd", ".db", "dbd", "dd."], 5):
        swim[y] = "." + row + swim[y][4:]
    bobber = [".......kk.......", ".......rr.......", ".......rr.......", ".......kk.......",
              ".....krrrrk.....", "....krwrrrok....", "....kwrrrrrk....", "....krrrrrrk....",
              "....kwwwwwwk....", "....kwwwwaak....", ".....kaaaak.....", "......kkkk......",
              ".......kk.......", ".......kk......."]
    frames = [sprite(rows, PALETTE) for rows in (trout, swim, bobber)]
    for rows in (["..w.", ".wc.", "wwcc", "wccs", ".ss."], [".ww.", "w..c", "c..c", ".ss."]):
        frames.append({(x+6, y+6): c for (x, y), c in sprite(rows, PALETTE).items()})
    # From the far bank the fish travels to the left.
    frames.extend(sprite([row[::-1] for row in rows], PALETTE) for rows in (trout, swim))
    return strip(frames, 16, 16)


UPDATE = (
    "v.birth = 2.3 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.slot = Math.clamp(Math.floor(v.birth * 20 - 0.001), 0, 25);"
    "v.float = v.slot < 4;"
    "v.back = v.slot == 5;"
    "v.fish = v.slot >= 4 && v.slot < 6;"
    "v.leap = Math.clamp((v.t - 0.79) / 0.89, 0, 1);"
    "v.dip = Math.clamp((v.t - 0.64) * 6, 0, 1) * Math.clamp((1.31 - v.t) * 5, 0, 1);"
    "v.late = v.birth > 0.79;"
    "v.f = Math.clamp((v.t - (v.late ? 1.65 : 0.79) - 0.18 * v.particle_random_1) * 2, 0, 1);"
    "v.a = v.particle_random_2 * 360;"
    "v.r = v.f * (0.22 + v.particle_random_3 * 0.45);"
    "v.x = v.float ? 0 : (v.fish ? -0.68 + 1.36 * v.leap : (v.late ? 0.68 : -0.68) + v.r * Math.cos(v.a));"
    "v.y = v.float ? 0.23 + 0.04 * Math.sin(v.t * 620) - v.dip * 0.18 : (v.fish ? 0.14 + 4.4 * v.leap * (1 - v.leap) : 0.04 + (0.85 + 2 * v.particle_random_4) * v.f * (1 - v.f));"
    "v.s = v.float ? 0.23 * Math.clamp(Math.min(v.t, 2.28 - v.t) * 6, 0, 1) * (1 - v.dip * 0.55) : (v.fish ? 0.39 * Math.clamp(Math.min(v.leap, 1 - v.leap) * 9, 0, 1) : 0.17 * Math.sin(180 * v.f));"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:fish_bite",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/fish_bite"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 1.24},
            "minecraft:emitter_rate_steady": {"spawn_rate": 40, "max_particles": 52},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "2.3 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.x", "v.y", "v.float ? 0.15 : (v.fish ? 0 : v.r * Math.sin(v.a))"],
                "rotation": "v.float ? 8 * Math.sin(v.t * 540) : (v.fish ? (v.back ? -1 : 1) * (64 - 128 * v.leap) : 0)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "v.float ? Math.cos(v.slot * 90) : (v.fish ? 0 : Math.cos(v.a))",
                        "v.float ? 0.12 : (v.fish ? (v.back ? -0.24 : 0.24) : 0.8)",
                        "v.float ? Math.sin(v.slot * 90) : (v.fish ? (v.back ? -1 : 1) : Math.sin(v.a))",
                    ],
                },
                "uv": {
                    "texture_width": 16, "texture_height": 16 * COUNT,
                    "uv": [0, "16 * (v.float ? 2 : (v.fish ? (v.back ? 5 : 0) + Math.mod(Math.floor(v.t * 10), 2) : (v.particle_random_4 > 0.35 ? 3 : 4)))"], "uv_size": [16, 16],
                },
            },
        },
    },
}
