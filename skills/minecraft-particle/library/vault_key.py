"""Treasure reveal: a gold key springs up, flashes along its teeth and scatters into stars."""
from pixels import sprite, strip

PREVIEW = {"every": 2.4, "width": 2.35, "height": 2.35, "floor": 0.0}
SECONDS = 4.80

COUNT = 6
PALETTE = {"w": "fffee5", "y": "ffdf60", "g": "eba52d", "b": "99491b",
           "d": "522437", "t": "30dad0", "s": "0c888d"}
KEY = """
.....byyygb.....
....bywwwygb....
...byygbggygb...
...bwg.tt.bgb...
...byb.ts.bgb...
...byg....ggb...
....bgyyyggb....
.....bbwgdb.....
......bygb......
......bwgb......
......bygb......
......bygbygb...
......bwgyggb...
......bygdbdb...
......bygyygb...
.......bbbbb....
""".split()


def texture():
    frames = []
    for band in (-4, 2, 7, 12):
        rows = ["".join("w" if c in "yg" and 0 <= y+x//3-band <= 2 else c
                        for x, c in enumerate(row)) for y, row in enumerate(KEY)]
        frames.append(sprite(rows, PALETTE))
    for star in (["...y...", "...w...", "..ywy..", "ywwwwwy", "..ywy..", "...w...", "...y..."], ["yy", "yg"]):
        d = (16-len(star)) // 2
        frames.append({(x+d, y+d): c for (x, y), c in sprite(star, PALETTE).items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.birth = 2.2 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.key = v.birth < 0.135;"
    "v.a = v.particle_random_1 * 360;"
    "v.f = Math.clamp((v.particle_age - (v.birth > 0.9 ? 1.69 - v.birth : 0)) * 1.65, 0, 1);"
    "v.r = v.key ? 0 : (0.61 + v.particle_random_3 * 0.34) * Math.sin(v.f * 90);"
    "v.y = 0.93 + 0.06 * Math.sin(v.t * 320) - 0.87 * Math.pow(Math.max(0, 1 - v.t * 2.7), 2);"
    "v.s = v.key ? 0.5 * Math.clamp(Math.min(v.t, 1.88 - v.t) * 6, 0, 1) : 0.17 * Math.sin(180 * v.f);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:vault_key",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/vault_key"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 1.65},
            "minecraft:emitter_rate_steady": {"spawn_rate": 14, "max_particles": 40},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "2.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r * Math.cos(v.a)", "v.y + v.r * Math.sin(v.a) * 0.8", "v.r * (v.particle_random_2 - 0.5)"],
                "rotation": "v.key ? 28 + 6 * Math.sin(v.t * 220) : 0",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 16, "texture_height": 16 * COUNT,
                    "uv": [0, "16 * (v.key ? Math.mod(Math.floor(v.t * 7), 4) : (v.f < 0.65 ? 4 : 5))"], "uv_size": [16, 16],
                },
            },
        },
    },
}
