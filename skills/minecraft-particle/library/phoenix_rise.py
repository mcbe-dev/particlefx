"""A firebird rises from a bed of embers, spreads its wings and scatters into sparks."""
from pixels import sprite, strip

TAGS = ["creature", "burst", "glow"]
PREVIEW = {"every": 2.12, "width": 3.7, "height": 3.85, "floor": 0}
SECONDS = 6.36
SIDE = 32
PALETTE = {"w": "fff8bd", "y": "ffd447", "o": "fa8f20", "r": "d73e19", "d": "84202a"}

BODY = """
......y....
....oyo....
...yyo..o..
..oywwyy...
...ywdyyo..
...oyyooo..
...oywy....
..oywwyo...
.rowwwyyr..
.roywwyor..
..ryyyor...
..royoor...
...ryor....
...oyro....
..oyo.rr...
..yr..or...
..o....r...
.r.........
""".split()
WINGS = [
    ["...y", "..yo", "..yyo", ".oywo", ".rywy", ".rywyor", ".royyyor", "..roowyyo", "..droyyyyyoo", "...drrooyyyy", "....ddrroooo", "......ddrrro", ".........ddr"],
    ["y", "yo", "oyo", "ryyo..y", ".ryyooo", "..oyyyo", "y..oyyyo", ".oyooyyyoo", "..ryoywwyyyoo", "....ryyyyyyyo", "..rrooooooyyo", "....rrrroooo", ".......dddrr"],
    ["", "", "", "", "", "yy", ".oyyo...yo", "..royyyyyyo", ".y..roywwyyyo", "..oyyooyyyyyo", "....roooooooy", "..rrooorrrro", ".....rrr..dr"],
]


def texture():
    frames = []
    for wing in WINGS:
        frame = {}
        for (x, y), c in sprite(wing, PALETTE).items():
            frame[x, y + 3] = frame[30-x, y + 3] = c
        frame.update({(x+10, y+6): c for (x,y), c in sprite(BODY, PALETTE).items()})
        frames.append(frame)
    for n in (3, 6):
        frames.append({(x,y): c for (x,y),c in frames[1].items() if (x*3+y*7)%9 >= n})
    for rows in (["..y", ".ywo", "owyo", ".or"], ["yw", "or"]):
        frames.append({(x+14,y+14): c for (x,y), c in sprite(rows, PALETTE).items()})
    return strip(frames, SIDE, SIDE)


UPDATE = (
    "v.birth = 2.0 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.bird = v.birth < 0.055;"
    "v.a = 360 * v.particle_random_1;"
    "v.u = Math.clamp((v.t - 0.32) / 1.23, 0, 1);"
    "v.v = Math.clamp((v.t - 1.36) / 0.61, 0, 1);"
    "v.r = v.bird ? 0 : (1 - v.u) * (0.35 + v.particle_random_2) + v.v * (0.61 + v.particle_random_3);"
    "v.lift = 0.24 + 1.91 * (1 - (1 - v.u) * (1 - v.u));"
    "v.y = v.bird ? v.lift : 0.09 + v.lift * v.u + 0.4 * v.particle_random_4 + v.v * (0.64 - 2.15 * v.particle_random_2) - v.v * v.v * 0.59;"
    "v.s = v.bird ? 1.36 * Math.clamp(Math.min(v.u * 3.7, (1.66 - v.t) * 7), 0, 1) : (0.31 + 0.30 * v.particle_random_4) * Math.clamp(Math.min(v.particle_age * 6, (1 - v.v) * 2.4), 0, 1);"
    "v.tile = v.bird ? (v.t > 1.51 ? 4 : (v.t > 1.4 ? 3 : Math.abs(2 - Math.mod(Math.floor(10 * v.t), 4)))) : (v.v > 0.3 || v.particle_random_2 > 0.6 ? 6 : 5);"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:phoenix_rise",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/phoenix_rise"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.71},
            "minecraft:emitter_rate_steady": {"spawn_rate": 72, "max_particles": 53},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "2.0 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r*Math.cos(v.a)", "v.y", "v.r*Math.sin(v.a)"],
                "rotation": "v.bird ? 0 : v.a + v.t * 130",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 7,
                    "uv": [0, "32 * v.tile"], "uv_size": [SIDE, SIDE],
                },
            },
        },
    },
}
