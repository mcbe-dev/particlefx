"""Mana relay: a violet source crystal transfers three luminous pulses into a dormant crystal."""
from pixels import sprite, strip

TECHNIQUE = "relay"
PREVIEW = {"every": 3.2, "width": 3.45, "height": 3.45, "floor": 0.0}
SECONDS = 6.40

COUNT = 6
PALETTE = {"d": "281a4c", "s": "582782", "b": "8a44d8", "m": "da83ff", "w": "fff0ff",
           "a": "6ff5fd", "c": "3797ce", "k": "383851", "g": "797590"}
STONE = """
.......ww.......
......wmmb......
.....wwmmmb.....
....wwmmmbbs....
...wwmmmmbbbs...
...wmmmmmbbbs...
...wbbwwbbsss...
...mmbwwbbsss...
...mmbbbbbsss...
...bmbbbbsssd...
...bmbbbbsssd...
....bmbbsssd....
.....bbsssd.....
......bssd......
.......sd.......
................
""".split()


def texture():
    off = dict(PALETTE, w="a9b8cf", m="797590", b="555575", s="37334f")
    on = dict(PALETTE, w="ffffff", m="acffff", b="45e0f9", s="277ac9", d="1b376c")
    frames = [sprite(STONE, colors) for colors in (PALETTE, off, on)]
    for rows in (["...a...", "..awa..", ".awwwa.", "awwwwwa", ".awwwa.", "..awa..", "...a..."],
                 [".mm.", "mwwm", "bwwb", ".bb."]):
        d = (16-len(rows)) // 2
        frames.append({(x+d, y+d): c for (x, y), c in sprite(rows, PALETTE).items()})
    stand = ["...gggggggggg...", "..gkkkkkkkkkkg..", "..kddddddddddk..", ".gkkkkkkkkkkkkg.",
             ".kdmmddmmddmmdk.", "gkkkkkkkkkkkkkkg", "kddddddddddddddk"]
    frames.append({(x, y+5): c for (x, y), c in sprite(stand, PALETTE).items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.birth = 3 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.i = Math.clamp(Math.floor(v.birth * 16 - 0.001), 0, 30);"
    "v.anchor = v.i < 4;"
    "v.base = v.i < 2;"
    "v.right = Math.mod(v.i, 2);"
    "v.j = Math.max(0, v.i - 4);"
    "v.tail = Math.mod(v.j, 9);"
    "v.f = Math.clamp((v.t - 0.48 - 0.59 * Math.floor(v.j / 9) - 0.043 * v.tail) * 1.34, 0, 1);"
    "v.arc = Math.sin(v.f * 180);"
    "v.charge = Math.clamp((v.t - 1.17) * 8, 0, 1);"
    "v.beat = Math.clamp(1 - Math.mod(Math.max(0, v.t - 1.17), 0.59) * 5, 0, 1) * v.charge;"
    "v.lift = 0.56 + 0.05 * Math.sin(270 * v.t + v.right * 180);"
    "v.fade = Math.clamp(Math.min(v.t, 3 - v.t) * 4, 0, 1);"
    "v.s = v.anchor ? (v.base ? 0.33 : 0.34 + v.right * v.beat * 0.085) * v.fade : (v.tail == 0 ? 0.26 : 0.24 - v.tail * 0.019) * Math.clamp(v.arc * 4, 0, 1);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crystal_relay",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/crystal_relay"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 1.95},
            "minecraft:emitter_rate_steady": {"spawn_rate": 32, "max_particles": 64},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.anchor ? (v.right * 2 - 1) * 0.95 : 1.9 * v.f - 0.95", "v.anchor ? (v.base ? 0.16 : v.lift) : 0.56 + v.arc * (1.03 + 0.07 * Math.sin(v.tail * 80))", "v.anchor ? 0 : v.arc * 0.15 * Math.cos(v.tail * 70)"],
                "rotation": "0",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 16, "texture_height": 16 * COUNT,
                    "uv": [0, "16 * (v.base ? 5 : (v.anchor ? (v.right ? (v.t > 1.17 ? 2 : 1) : (v.t > 2.22 ? 1 : 0)) : (v.tail < 3 ? 3 : 4)))"], "uv_size": [16, 16],
                },
            },
        },
    },
}

# Preserve the dimensions and local offsets of each crystal face.
path = PARTICLE["particle_effect"]["components"]["minecraft:particle_motion_parametric"]["relative_position"]
progress = "(v.anchor ? v.right : v.f)"
path[0] = f"({path[0]}) + ((v.linked??0) ? 0.95 + (v.dx-1.9)*{progress} : 0)"
path[1] = f"({path[1]}) + (v.dy??0)*{progress}"
path[2] = f"({path[2]}) + (v.dz??0)*{progress}"
