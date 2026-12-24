"""Alternating spectral paw prints lead forward and dissolve toe by toe. Set variable.yaw at the feet."""
from pixels import sprite, strip

TECHNIQUE = "ground"
PREVIEW = {"focus_z": 3.45, "every": 2.7, "width": 3.45, "height": 3.45, "floor": 0.0}
SECONDS = 5.40

COUNT = 4
PALETTE = {"w": "f0faff", "a": "80dcff", "m": "678aff", "b": "7954cc"}
PAW = """
......aw....
......aaw...
..aa..mma...
.maaw....aw.
.maaaw...aaw
bmaaaaw..mma
bmaaaaw.....
.maaaw...aw.
.maaw....aaw
..mm.....mma
......aaw...
......mma...
""".split()


def texture():
    frames = []
    for i in range(COUNT):
        rows = ["".join(c if i < 2 or (x + 3*y) % 5 > 2*i-4 else "."
                        for x, c in enumerate(row)) for y, row in enumerate(PAW)]
        frames.append(sprite(rows, PALETTE if i == 0 else dict(PALETTE, w="cbffff", a="60d3ff", m="557aff")))
    return strip(frames, 12, 12)


# Round birth time to the nearest quarter-second tick. The first emission is step zero.
UPDATE = (
    "v.i = Math.clamp(Math.floor(((v.duration??2.5) - v.particle_lifetime) * 4 - 0.5), 0, (v.steps??5));"
    "v.t = v.particle_age;"
    "v.h = v.bearing??(90+(v.yaw??0));"
    "v.forward = 2.65+v.i*0.43;"
    "v.side = Math.mod(v.i, 2) * 2 - 1;"
    "v.s = 0.214 * Math.clamp(v.t * 13, 0, 1) * Math.clamp((1.04 - v.t) * 6, 0, 1);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spirit_tracks",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/spirit_tracks"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": "(v.steps??5)*0.25+0.30"},
            "minecraft:emitter_rate_steady": {"spawn_rate": 4, "max_particles": 40},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "(v.duration??2.5) - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    "(v.linked??0) ? v.dx*v.i/v.steps-v.side*0.155*Math.sin(v.bearing) : v.forward*Math.cos(v.h)-v.side*0.155*Math.sin(v.h)",
                    "0.065+Math.max(0,v.t-0.67)*0.36+(v.dy??0)*v.i/(v.steps??5)",
                    "(v.linked??0) ? v.dz*v.i/v.steps+v.side*0.155*Math.cos(v.bearing) : v.forward*Math.sin(v.h)+v.side*0.155*Math.cos(v.h)",
                ],
                "rotation": "-v.side * 8",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {"mode": "custom", "custom_direction": ["-0.21*Math.sin(v.h)", 1, "0.21*Math.cos(v.h)"]},
                "uv": {
                    "texture_width": 12, "texture_height": 12 * COUNT,
                    "uv": [0, "12 * (v.t < 0.19 ? 0 : (v.t < 0.74 ? 1 : (v.t < 0.8 ? 2 : 3)))"], "uv_size": [12, 12],
                },
            },
        },
    },
}
