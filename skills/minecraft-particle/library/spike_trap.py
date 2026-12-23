"""Dungeon trap: nine warning slits flash red, then iron teeth snap up and retract."""
from pixels import sprite, strip

PREVIEW = {"every": 2.9, "width": 3.05, "height": 3.05, "floor": 0.0}
SECONDS = 5.80

COUNT = 4
BLADE_WIDTH = 15
HALF_HEIGHT = 0.5
PALETTE = {"k": "211f29", "d": "414458", "s": "788295", "a": "b8c9d5", "w": "efffff",
           "m": "56677c", "l": "93a7bb", "r": "a92a32", "o": "ff5927", "y": "ffe271"}


def texture():
    # Draw at full extension. Only the rows above the floor are sampled.
    spike = """
.......w.......
.......w.......
......aws......
......aws......
......awl......
......awl......
.....sawlm.....
.....lawlm.....
.....lawsm.....
.....lwwsm.....
....sawaamd....
....lawaamd....
....lawasmd....
....lawlsmd....
...slawlsmdd...
...sawalsmmd...
...sawalsmmd...
...saawlsmdd...
..mlaaalsmmdk..
..slawalssmdk..
..slawalsmmdk..
..slaaalsmmdk..
..mllaalsmmdk..
..mslaalssmdk..
.dmslaalssmddk.
.dmsllalssmddk.
.dmsllllsmmdkk.
.ddmmsssmmddkk.
.kddddddddddkk.
swwaaallllsssmm
msssssmmmmmdddk
kdddddddddddddk
""".split()
    assert len(spike) == 32 and all(len(row) == BLADE_WIDTH for row in spike)
    frames = [sprite(spike, PALETTE)]
    for line, tip in (("r", "o"), ("o", "y"), ("d", "s")):
        rows = [["."] * 32 for _ in range(32)]
        for y in range(32):
            for x in range(32):
                if min(x, y, 31-x, 31-y) == 0:
                    rows[y][x] = line if (x+y) % 6 < 4 else "."
                if min(x, 31-x) + min(y, 31-y) < 3:
                    rows[y][x] = tip
        for cx in (6, 16, 26):
            for cy in (6, 16, 26):
                for y in range(-3, 4):
                    for x in range(-3, 4):
                        d = abs(x) + abs(y)
                        if d <= 3:
                            rows[cy+y][cx+x] = tip if d == 3 else line if d == 2 else "k"
        frames.append(sprite(rows, PALETTE))
    return strip(frames, 32, 32)


UPDATE = (
    "v.birth = 2.7 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.slot = Math.clamp(Math.floor(v.birth * 24 - 0.001), 0, 36);"
    "v.base = v.slot == 0;"
    "v.i = Math.floor((v.slot - 1) / 4);"
    "v.a = v.slot * 90;"
    "v.row = Math.floor(v.i / 3);"
    "v.h = Math.clamp((v.t - 1.58 - v.row * 0.055) * 10, 0, 1) * Math.clamp((2.47 - v.t + v.row * 0.04) * 4, 0, 1);"
    "v.rows = Math.floor(32 * v.h + 0.5);"
    f"v.half = {HALF_HEIGHT} * v.rows / 32;"
    "v.span = 0.88 * Math.clamp(Math.min(v.t, 2.7 - v.t) * 8, 0, 1);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spike_trap",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/spike_trap"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 1.55},
            "minecraft:emitter_rate_steady": {"spawn_rate": 48, "max_particles": 80},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "2.7 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.base ? 0 : (Math.mod(v.i, 3) - 1) * 0.55", "0.018 + (v.base ? 0 : v.half)", "v.base ? 0 : (v.row - 1) * 0.55"],
                "rotation": "0",
            },
            "minecraft:particle_appearance_billboard": {
                "size": [f"v.base ? v.span : {HALF_HEIGHT * BLADE_WIDTH / 32}", "v.base ? v.span : v.half"],
                "facing_camera_mode": "direction_z",
                "direction": {"mode": "custom", "custom_direction": ["v.base ? 0 : Math.cos(v.a)", "v.base ? -1 : 0", "v.base ? 0 : Math.sin(v.a)"]},
                "uv": {
                    "texture_width": 32, "texture_height": 32 * COUNT,
                    "uv": [0, "32 * (v.base ? (v.t < 1.6 ? 1 + Math.mod(Math.floor(v.t * 5), 2) : 3) : 0)"],
                    "uv_size": [f"v.base ? 32 : {BLADE_WIDTH}", "v.base ? 32 : Math.max(1, v.rows)"],
                },
            },
        },
    },
}
