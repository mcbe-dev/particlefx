"""Hard landing: low puffs rush away from the feet as small clods jump and fall."""
from pixels import sprite, strip

PREVIEW = {"every": 1.1, "width": 3.05, "height": 3.05, "floor": 0.0}
SECONDS = 3.30

COUNT = 8
PALETTE = {"w": "e0cfb1", "l": "baa589", "m": "94806b", "b": "695440", "d": "473831"}


def texture():
    puffs = [
        ["", "", "..www...", ".wwlll..", "..llm..."],
        ["", "..ww....", ".wwwll..", "wwlllll.", ".llllmm.", "..mmm..."],
        ["...ww...", "..wwwll.", ".wwllll.", "wlllmlll", "llllmmll", ".lmmmmmb", "..mmmb.."],
        ["..wl..l.", ".wlll.ll", "wl.lll.m", "ll..lllm", ".lm..mm.", "llmmmm.b", "..mm.b.."],
        [".l..ll..", "..ll..lm", "wl....l.", ".l.....m", "lmm..m..", "..m.mmb."],
        ["...l....", ".l....m.", ".....l..", "m.......", "..m...m."],
        ["........", "..l.....", "........", "......m."],
        ["", "", "..llm...", "..mbb...", "..bbd..."],
    ]
    return strip([sprite(rows, PALETTE) for rows in puffs], 8, 8)


UPDATE = (
    "v.t = v.particle_age / v.particle_lifetime;"
    "v.a = 360 * v.particle_random_1;"
    "v.rock = v.particle_random_2 < 0.34;"
    "v.r = 0.22 + (0.49 + 0.62 * v.particle_random_3) * (1 - (1 - v.t) * (1 - v.t));"
    "v.y = v.rock ? 0.045 + (1.3 + 1.6 * v.particle_random_4) * v.t * (1 - v.t) : 0.12 + v.t * (0.17 + 0.35 * v.particle_random_4);"
    "v.s = v.rock ? 0.105 * Math.clamp((1 - v.t) * 4, 0, 1) : 0.135 + 0.092 * v.particle_random_2;"
    "v.frame = v.rock ? 7 : Math.min(6, Math.floor(v.t * 7));"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:heavy_landing",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/heavy_landing"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.1},
            "minecraft:emitter_rate_instant": {"num_particles": 24},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "0.49 + 0.35 * v.particle_random_3"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r * Math.cos(v.a)", "v.y", "v.r * Math.sin(v.a)"],
                "rotation": "v.rock ? v.a + 350 * v.t : 40 * (v.particle_random_4 - 0.5) * v.t",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 8 * COUNT,
                    "uv": [0, "8 * v.frame"], "uv_size": [8, 8],
                },
            },
        },
    },
}
