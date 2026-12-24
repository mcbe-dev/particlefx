"""Drain life from ahead into a heart near the caster. Spawn at the feet and set variable.yaw."""
from pixels import sprite, strip

TAGS = ["trail", "orbit", "glow"]
TECHNIQUE = "siphon"
PREVIEW = {"focus_z": 2.25, "every": 2.05, "width": 4.5, "height": 3.6, "floor": 0}
SECONDS = 6.15

PALETTE = {"w": "fff2d9", "p": "ff9d9a", "r": "ff384f", "c": "ba1948", "d": "661635"}
ART = [
    [".rrr.rrr.", "rpwwrpppr", "rwwprrrrc", "rprrrrrrc", "crrrrrrcc", ".crrrrcc.", "..crrcc..", "...ccc...", "....d...."],
    ["", "", "....w..", "...wpp.", "..wprrc", "...rrc.", "....c.."],
    ["", "", "", "....p.", "...prr", "....c."],
    ["", "....p...", "....w...", "...www..", ".pwwwwwp", "...www..", "....w...", "....p..."],
]


def texture():
    return strip([sprite(rows, PALETTE) for rows in ART], 9, 9)


UPDATE = (
    "v.live = v.linked??0;"
    "v.birth = v.live ? 0.05+0.70*v.particle_random_1 : 1.89-v.particle_lifetime;"
    "v.t = (v.live?v.clock+0.14-v.particle_lifetime:v.birth) + v.particle_age;"
    "v.heart = v.live ? v.receiver : v.birth <= 0.05;"
    "v.u = Math.clamp((v.t - v.birth + 0.02 * v.particle_random_2) / 0.84, 0, 1);"
    "v.a = 120 * Math.floor(v.particle_random_3 * 3) + 350 * v.u + 75 * v.t;"
    "v.r = Math.sin(180 * v.u) * (0.34 + 0.15 * v.particle_random_4);"
    "v.pulse = Math.clamp((v.t - 0.73) * 4, 0, 1);"
    "v.y = v.heart ? 1.06 + (v.live ? 0.42 : 0.2) * v.pulse + 0.44 * Math.max(0, v.t - 1.5) : 1.06 + (v.live ? 0.42 : 0.2) * v.u + v.r * Math.sin(v.a);"
    "v.s = v.heart ? v.pulse * (0.33 + 0.07 * Math.sin(v.t * 1080)) * Math.clamp((1.88 - v.t) * 4.6, 0, 1) : (0.10 + 0.14 * v.particle_random_4) * Math.clamp(Math.min(v.u, 1 - v.u) * 8, 0, 1);"
    "v.frame = v.heart ? 0 : (v.u > 0.87 ? 3 : (v.particle_random_4 > 0.53 ? 1 : 2));"
    "v.h = v.bearing ?? (v.heading ?? (90 + (v.yaw??0)));"
    "v.along = (v.linked??0) ? v.distance*(v.heart?1:v.u) : (v.heart ? 1.35 : 4.10 - 2.75 * v.u);"
    "v.across = (v.heart ? 0 : v.r * Math.cos(v.a)) + (v.live ? 0 : 0.36*(v.heart ? 1 : v.u));"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:life_siphon",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/life_siphon"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": "(v.linked??0)?0.06:0.75"},
            "minecraft:emitter_rate_steady": {"spawn_rate": "(v.linked??0)?(v.receiver?20:480):80", "max_particles": 60},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "((v.linked??0)?0.14:1.89)-v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.along * Math.cos(v.h) - v.across * Math.sin(v.h)", "v.y + (v.live ? (v.dy-0.42)*(v.heart?1:v.u)-1.06 : 0)", "v.along * Math.sin(v.h) + v.across * Math.cos(v.h)"],
                "rotation": "0",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 9, "texture_height": 9 * len(ART),
                    "uv": [0, "9 * v.frame"], "uv_size": [9, 9],
                },
            },
        },
    },
}
