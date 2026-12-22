"""Rose snare: hooked briars climb the body, bloom in red and unwind from the top."""
from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 2.8, "height": 2.8, "floor": 0.0, "body": True}
SECONDS = 6.8
SLOTS, RATE = 34, 24

STEM = """
............
..l.........
..lg....l...
...gg..lg...
...gmg.gm...
..lgllggmmm.
..gggggm....
..mmggg.....
.lgmgmgl....
.gm..mggl...
.....m..g...
............
""".split()
BLOOM = """
....rrr.....
..rrepppr...
.rpepprrer..
.rpeerrper..
rprrewwperr.
rerperrreer.
.erpppeerri.
.ieeerrrii..
..iiieeiigl.
.lggiiggmm..
.gmm..mggl..
.........g..
""".split()
LEAF = """
.........ll.
.......lllg.
.....llglgg.
....lgglggm.
...lgglggm..
..lgglgggm..
..gglggmm...
..glggm.....
..lgmm......
.gm.........
.m..........
............
""".split()
PALETTE = {"l": "b1f36e", "g": "459d51", "m": "164a42", "w": "fff4cb",
           "p": "ff98a4", "r": "fa4057", "e": "bd1f48", "i": "681e3d"}
FRAMES = [STEM, LEAF, BLOOM]
WIDTH = HEIGHT = 12


def texture():
    return strip([sprite(rows, PALETTE) for rows in FRAMES], WIDTH, HEIGHT)


# Keep the birth slot fixed. Replay growth backwards in the original release window.
UPDATE = (
    "v.birth = 3.2 - v.particle_lifetime;"
    "v.remaining = Math.max(0, v.particle_lifetime - v.particle_age);"
    "v.clock = Math.min(v.birth + v.particle_age, v.remaining * 2.5);"
    f"v.slot = Math.clamp(Math.floor(v.birth * {RATE} - 0.001), 0, {SLOTS - 1});"
    "v.grow = Math.clamp((v.clock - v.slot / 24) * 8, 0, 1);"
    "v.open = Math.clamp((v.clock - 1.35 - 0.018 * v.slot) * 6, 0, 1);"
    "v.bud = Math.mod(v.slot, 6) == 3;"
    "v.leaf = Math.mod(v.slot, 3) == 1;"
    "v.angle = v.emitter_random_1 * 360 + v.slot * 23.1 + 24 * v.grow;"
    "v.radius = 0.53 + 0.024 * Math.sin(v.slot * 58) + 0.055 * (1 - v.grow);"
    "v.scale = v.grow * (0.154 + (v.bud ? v.open * 0.02 : 0));"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rose_snare",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/rose_snare"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": SLOTS / RATE},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE * 2, "max_particles": SLOTS * 2},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.radius * Math.cos(v.angle)", "0.11 + v.slot * 0.049",
                                      "v.radius * Math.sin(v.angle)"],
                "rotation": "v.bud ? 22 * Math.sin(v.slot * 83) : v.slot * 137",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.scale", "v.scale"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * len(FRAMES),
                    "uv": [0, "12 * (v.bud && v.open > 0.3 ? 2 : (v.leaf ? 1 : 0))"], "uv_size": [WIDTH, HEIGHT],
                },
            },
        },
    },
}
