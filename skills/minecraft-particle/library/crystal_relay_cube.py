"""Cube relay: a rotating violet cube transfers three luminous pulses into a dormant crystal."""
from pixels import sprite, strip

TECHNIQUE = "relay"
PREVIEW = {"every": 4.2, "width": 3.45, "height": 3.45, "floor": 0.0}
SECONDS = 8.40

COUNT = 13
PALETTE = {"d": "321453", "s": "6225a4", "b": "9640df", "m": "df92ff", "w": "fff2ff",
           "a": "6ff5fd", "k": "383851", "g": "797590", "n": "242035", "l": "aaa8bf"}
FACET = """
mmmmmmmmmmmmmmmb
mwwmmbbbbbbbbbbs
mwmmbbbbbbbbmbss
mmmbbbbsbbbmbbss
mmbbbbsmsbbbbsss
mbbbbsmmmsbbssbs
mbbbsmmwmmsssbbs
mbbsmmwwwmmsbbbs
mbbsmmwwwmmsbbss
mbbbsmmwmmssbsss
mbbbbsmmmssbssss
mbmbbbsmssbsssss
mmbbbbbssbssssds
mbbbbbbbbssssdds
mbbbsssssssdddds
sssssssssssssssd
""".split()


def texture():
    off = dict(PALETTE, w="c8d9eb", m="8693ad", b="565c7c", s="393654", d="242036")
    on = dict(PALETTE, w="ffffff", m="acffff", b="39d9f0", s="2276b9", d="192c72")
    frames = []
    for colors in (PALETTE, off, on):
        frames.append(sprite(FACET, colors))
        frames.append(sprite(FACET, dict(colors, m=colors["b"], b=colors["s"], s=colors["d"])))
        frames.append(sprite(FACET, dict(colors, s=colors["b"], b=colors["m"], m=colors["w"])))
    for rows in (["...a...", "..awa..", ".awwwa.", "awwwwwa", ".awwwa.", "..awa..", "...a..."],
                 [".mm.", "mwwm", "bwwb", ".bb."]):
        d = (16-len(rows)) // 2
        frames.append({(x+d, y+d): c for (x, y), c in sprite(rows, PALETTE).items()})
    stand = ["lggggggggggggggl", "gkkkkkkkkkkkkkkg", "knnmnnnmmnnnmnnk", "gkkkkkkkkkkkkkkg", "nnnnnnnnnnnnnnnn"]
    frames.append(sprite(stand, PALETTE))
    lid = ["".join("lkgkn"[min(x, y, 15-x, 15-y, 4)] for x in range(16)) for y in range(16)]
    frames.append(sprite(lid, PALETTE))
    # Two clear rows on each edge keep the stand out of the moving glints.
    return strip([{(x, y + 2): c for (x, y), c in frame.items()} for frame in frames], 16, 20)


# Alternate left and right. First five faces per pedestal, then all six per cube.
# Each pulse uses six pairs of glints. Shared time keeps adjacent faces together.
UPDATE = (
    "v.birth = 4 - v.particle_lifetime;"
    "v.clock = v.birth + v.particle_age;"
    "v.t = v.clock - 1;"
    "v.i = Math.clamp(Math.floor(v.birth * 20 - 0.001), 0, 57);"
    "v.anchor = v.i < 22;"
    "v.base = v.i < 10;"
    "v.right = Math.mod(v.i, 2);"
    "v.face = Math.floor(v.i / 2) - (v.base ? 0 : 5);"
    "v.cap = v.face >= 4;"
    "v.j = Math.max(0, Math.floor((v.i - 22) / 2));"
    "v.tail = Math.mod(v.j, 6);"
    "v.f = Math.clamp((v.t - 0.48 - 0.59 * Math.floor(v.j / 6) - 0.066 * v.tail) * 1.34, 0, 1);"
    "v.arc = Math.sin(v.f * 180);"
    "v.charge = Math.clamp((v.t - 1.17) * 8, 0, 1);"
    "v.beat = Math.clamp(1 - Math.mod(Math.max(0, v.t - 1.17), 0.59) * 5, 0, 1) * v.charge;"
    "v.lift = 0.56 + 0.05 * Math.sin(270 * v.t + v.right * 180);"
    "v.fade = Math.clamp(Math.min(v.clock - (v.base ? 0.49 : 1.09), 4 - v.clock) * 4, 0, 1);"
    "v.turn = v.base ? 0 : 25 + v.t * (v.right ? -45 : 45);"
    "v.a = v.face * 90 + v.turn;"
    "v.s = v.anchor ? (v.base ? 0.34 : 0.225 + v.right * v.beat * 0.045) * v.fade : (0.27 - v.tail * 0.024) * Math.clamp(v.arc * 4, 0, 1);"
    "v.h = v.base ? v.s * 0.3125 : v.s;"
    "v.nx = v.cap ? 0 : Math.cos(v.a);"
    "v.ny = v.cap ? (v.face == 4 ? 1 : -1) : 0;"
    "v.nz = v.cap ? 0 : Math.sin(v.a);"
    "v.state = v.right ? (v.t > 1.17 ? 2 : 1) : (v.t > 2.22 ? 1 : 0);"
    "v.shade = v.face == 4 ? 2 : (v.face == 5 || Math.mod(v.face, 2) == 0 ? 1 : 0);"
    "v.tile = v.base ? (v.cap ? 12 : 11) : (v.anchor ? v.state * 3 + v.shade : (v.tail < 2 ? 9 : 10));"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crystal_relay_cube",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/crystal_relay_cube"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 2.91},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 175},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "4 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    "v.anchor ? (2 * v.right - 1) * 0.95 + v.s * v.nx : 1.9 * v.f - 0.95",
                    "v.anchor ? (v.base ? 0.01 + v.h : v.lift) + v.h * v.ny : 0.56 + v.arc * (1.03 + 0.07 * Math.sin(v.tail * 80))",
                    "v.anchor ? v.s * v.nz : v.arc * 0.15 * Math.cos(v.tail * 70)",
                ],
                "rotation": "v.anchor ? -v.ny * v.turn : 0",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.base && !v.cap ? v.h : v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "v.anchor ? v.nx : 0",
                        "v.anchor ? -v.ny : 0.68",
                        "v.anchor ? v.nz : 2 * v.right - 1",
                    ],
                },
                "uv": {
                    "texture_width": 16, "texture_height": 20 * COUNT,
                    "uv": [0, "20 * v.tile + 2"], "uv_size": [16, "v.base && !v.cap ? 5 : 16"],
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
