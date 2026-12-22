"""Spell archive: open grimoires turn their pages and release golden runes as a spell charges."""
from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 2.8, "height": 2.8, "floor": 0.0, "body": True}
SECONDS = 6.8
SLOTS, RATE = 48, 24

WIDTH, HEIGHT = 20, 16
PALETTE = {
    "k": "341f21", "r": "702528", "s": "ae4133", "g": "dfa241", "y": "ffe285",
    "i": "755035", "h": "af8051", "t": "d6ae72", "p": "ebd099", "w": "fff0c1",
}

# Each half runs from the outside edge toward the binding.
LEFT = """
...pppp...
.ppwwwwppt
gtwwwwwpph
rpwiiwpwpt
spwihwpppt
rpwwwwwwph
rpwhiiiwpt
spwwwwwwpt
rpwiiwhwpt
rpwwwwppth
ghttppptth
yrhhhttthi
kssrrhhhrk
.kkkrrrsrk
....kkksr.
.......r..
""".split()
RIGHT = """
...pppp...
.ppwwwwppt
gtwwpwwwph
rpwhiiiwpt
spwwwwwppt
rpwiiwhwph
rpwwwwwppt
spwihiwwpt
rpwwwwwwpt
rpwwppppth
ghttppptth
yrhhhttthi
kssrrhhhrk
.kkkrrrrrk
....kkkkk.
..........
""".split()
COVER = """
...kkkk...
.kksssrkk.
gygsssssrr
ygssrrrssk
grsrrrrsrk
krssrrrsrk
krsrrrssrk
krsrrrrsrk
krssrrrsrk
krssrrrsrk
grssssssrg
ygsrrrrrrg
kgrrkkkrrk
.kkk...kkk
..........
..........
""".split()
LEAF = """
..pppppppt
ppwwwwwwpt
pwwwwwwppt
pwiihwiiwt
pwwwwwwwpt
pwhiiihwpt
pwwwwwwppt
pwiiwihwpt
pwwwwwwwpt
pwhiiihwpt
pwwwwwwppt
pwwppppptt
pttthhhhht
""".split()
RUNES = [
    ["..y..", ".ywy.", "y.w.y", "..w..", "..y..", ".y.y."],
    ["y...y", "wy.yw", "w.y.w", ".y.y.", "y...y", "....y"],
    [".yyy.", "w...y", "w.y.y", "w.y..", "..w..", "..y.."],
]


def texture():
    pages = [sprite([a + b[::-1] for a, b in zip(LEFT, RIGHT)], PALETTE)]
    for rune in RUNES:
        pages.append(sprite([""] * 5 + ["......." + row for row in rune], PALETTE))
    pages.append(sprite(["".join(c * 2 for c in row) for row in LEAF], PALETTE))
    pages.append(sprite([row + row[::-1] for row in COVER], PALETTE))
    return strip(pages, WIDTH, HEIGHT)


# Recover a shared clock and a stable slot from each particle's birth time.
UPDATE = (
    "v.birth = 3.2 - v.particle_lifetime;"
    "v.clock = v.birth + v.particle_age;"
    f"v.slot = Math.clamp(Math.floor(v.birth * {RATE} - 0.001), 0, {SLOTS - 1});"
    "v.i = Math.floor(v.slot / 2);"
    "v.sheet = v.i >= 4 && v.i < 8;"
    "v.book = Math.mod(v.i, 4);"
    "v.row = Math.floor(v.i / 4);"
    "v.age = Math.max(0, v.clock - v.i / 12);"
    "v.rune = v.row > 1;"
    "v.grow = Math.sin(90 * Math.clamp(v.age * 4, 0, 1));"
    "v.out = Math.clamp((v.clock - 2.55 - 0.06 * v.book) * 2.2, 0, 1);"
    "v.fly = v.rune ? Math.mod(v.age * 0.77, 1) : 0;"
    "v.angle = 20 + 90 * v.book + v.emitter_random_1 * 45 + v.clock * 94 - v.fly * 48;"
    "v.radius = 0.76 + 0.06 * Math.sin(v.clock * 255) - v.fly * 0.18;"
    "v.tilt = v.rune ? 0.26 : 0.83 + 0.21 * Math.sin(v.clock * 250 + v.book * 91);"
    "v.y = 0.63 + 0.17 * Math.sin(v.clock * 235 + 180 * v.book) + (v.rune ? 0.29 + 0.90 * v.fly : 0);"
    "v.size = v.grow * (1 - v.out) * (v.rune ? Math.sin(v.fly * 180) * 0.94 : 1);"
    "v.flip = Math.min(1, Math.mod(v.clock * 1.2 + v.book * 0.23, 1) * 1.55);"
    # Rotate a page around the inclined spine of its book.
    "v.turn = v.sheet ? 180 * v.flip : 0;"
    "v.norm = Math.sqrt(1 + v.tilt * v.tilt);"
    "v.c = Math.cos(v.turn) / v.norm;"
    "v.s = Math.sin(v.turn);"
    "v.nx = v.c * Math.cos(v.angle) - v.s * Math.sin(v.angle);"
    "v.nz = v.c * Math.sin(v.angle) + v.s * Math.cos(v.angle);"
    "v.offset = v.sheet ? 0.14 * v.size : 0;"
    "v.x = v.radius * Math.cos(v.angle) + v.offset * (Math.sin(v.angle) * Math.cos(v.turn) + Math.cos(v.angle) * v.s / v.norm);"
    "v.z = v.radius * Math.sin(v.angle) - v.offset * (Math.cos(v.angle) * Math.cos(v.turn) - Math.sin(v.angle) * v.s / v.norm);"
    "v.face = Math.mod(v.slot, 2) == 0 ? 1 : -1;"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spell_archive",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/spell_archive"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": SLOTS / RATE},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE * 2, "max_particles": SLOTS * 2},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.x", "v.y + 0.25 * v.out + v.offset * (0.27 + v.s * v.tilt / v.norm)",
                                      "v.z"],
                "rotation": "v.face * 40 * v.s",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["(v.sheet ? (v.s > 0.01 ? 0.14 : 0) : 0.345) * v.size", "(v.sheet ? 0.185 : 0.268) * v.size"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.face * v.nx", "v.face * v.tilt * v.c", "v.face * v.nz"],
                },
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * (len(RUNES) + 3),
                    "uv": [0, "16 * (v.sheet ? 4 : v.rune ? 1 + Math.mod(v.i, 3) : (v.face > 0 ? 0 : 5))"], "uv_size": [WIDTH, HEIGHT],
                },
            },
        },
    },
}
