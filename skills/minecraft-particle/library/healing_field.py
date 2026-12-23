"""Healing field. A wreath of sprouts opens around a sunlit cross, then sheds healing motes."""
from pixels import sprite, strip

TAGS = ["magic", "glow", "icon"]
PREVIEW = {"every": 2.45, "width": 3.65, "height": 3.3, "floor": 0}
SECONDS = 7.35
SIDE = 32
PALETTE = {
    "w": "fff3be", "y": "e5b956", "o": "a25b29", "a": "c4e28d",
    "l": "8cba57", "g": "568c43", "d": "2b5836", "t": "357668", "m": "7dce99",
}

# A curling stem, a cluster of veined leaves and a small golden flower.
SPROUT = """
..............a.
........la...alg
.......lag..algd
....a..lgd.alggd
...ala.gd.lggdd.
..algladdggdd...
..alggldggd...w.
...agggdgdd..wyw
....dgddd.....o.
.....gdd..lla...
...ldgd..algd...
..algdd.llgd....
.algdgddggd.....
.lgd.dgdd.......
.gd...d.........
................
""".split()
CROSS = """
....tttt....
....maad....
....maad....
....maad....
tmmmm aamm mmt
taaaa ww aaaad
taaaa ww aaaad
tdddd aa ddddt
....maad....
....maad....
....maad....
....tddt....
""".replace(" ", "").split()


def texture():
    foliage = {}
    for i in range(4):
        for (x, y), c in sprite(SPROUT, PALETTE).items():
            for _ in range(i):
                x, y = SIDE - 1 - y, x
            foliage[x, y] = c
    center = {(x + 10, y + 10): c for (x, y), c in sprite(CROSS, PALETTE).items()}
    frames = []
    for tick in range(10):
        frame = {p: c for p, c in center.items() if max(abs(p[0]-15.5), abs(p[1]-15.5)) < tick * 2}
        if tick >= 3:
            for (x, y), c in foliage.items():
                if max(abs(x-15.5), abs(y-15.5)) <= tick * 1.8:
                    frame[x, y] = c
        frames.append(frame)
    for rows in (["..mm..", "..aa..", "mawwam", "gawwag", "..ag..", "..gd.."],
                 ["....a.", "...ald", "..algd", ".lgdd.", ".gd...", "d....."]):
        frames.append(sprite(rows, PALETTE))
    return strip(frames, SIDE, SIDE)


UPDATE = (
    "v.birth = 2.25 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.floor = v.birth <= 0.0501;"
    "v.leaf = v.particle_random_2 < 0.46;"
    "v.u = Math.clamp((v.t - 0.33 - (v.birth > 0.41 ? 0.64 : 0) - 0.26 * v.particle_random_3) / 0.95, 0, 1);"
    "v.a = 137.5 * Math.floor(v.birth * 60 + 0.01);"
    "v.r = v.floor ? 0 : (0.74 + 0.49 * v.particle_random_4) * (1 - 0.37 * v.u);"
    "v.y = v.floor ? 0.025 : 0.09 + (1.15 + v.particle_random_4) * v.u;"
    "v.s = v.floor ? 1.29 : (v.leaf ? 0.089 : 0.12) * Math.sin(180 * v.u);"
    "v.tile = v.floor ? Math.clamp(Math.floor(Math.min(v.t - 0.05, 2.16 - v.t) * 24), 0, 9) : (v.leaf ? 11 : 10);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:healing_field",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/healing_field"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.78},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 48},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "2.25 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r * Math.cos(v.a)", "v.y", "v.r * Math.sin(v.a)"],
                "rotation": "v.floor ? 45 : (v.leaf ? 85 * Math.sin(v.u * 360 + v.a) : 0)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.floor ? 0 : Math.cos(v.a)", "v.floor ? -1 : 0.46", "v.floor ? 0 : Math.sin(v.a)"],
                },
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 12,
                    "uv": [0, "32 * v.tile"], "uv_size": ["v.floor ? 32 : 6", "v.floor ? 32 : 6"],
                },
            },
        },
    },
}
