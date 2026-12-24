"""A caustic glob arcs forward and splashes into bubbling drops. Spawn at the feet and set variable.yaw."""
from pixels import sprite, strip

TAGS = ["trail", "burst"]
TECHNIQUE = "ground"
PREVIEW = {"focus_z": 2.1, "every": 1.8, "width": 4.6, "height": 3.2, "floor": 0}
SECONDS = 5.4

PALETTE = {"w": "f4ffb8", "y": "b9fa39", "l": "71cc26", "g": "38943b", "d": "206046", "p": "704499"}
ART = [
    ["..gggg..", ".gyyyyl.", "gywwylld", "gywylgld", "gyylggld", "gllggpgd", ".glgggd.", "..dddd.."],
    ["", "...y....", "..ywy...", ".ywyll..", ".yllgg..", "..ggg..."],
    ["", "", "..yyg...", ".y..lg..", ".g..yg..", "..lgg..."],
    ["", "", "..y.....", ".....l..", "...g...."],
    ["", "", "", "..wyy...", ".yllggg.", "..gggd.."],
]


def texture():
    return strip([sprite(rows, PALETTE) for rows in ART], 8, 8)


UPDATE = (
    "v.t = Math.min(1, v.particle_age / 0.58);"
    "v.h = v.yaw??0;"
    "v.forward = 0.95+2.58*v.t;"
    "v.a = 360 * v.particle_random_1;"
    "v.u = Math.clamp((v.particle_age - 0.58) / (0.32 + 0.42 * v.particle_random_2), 0, 1);"
    "v.r = (1 - (1 - v.u) * (1 - v.u)) * (0.34 + 0.91 * v.particle_random_3);"
    "v.pool = v.particle_random_4 < 0.31;"
    "v.y = v.t < 1 ? 0.14 + (1 - v.t) * (1 + 5.3 * v.t) : 0.09 + (v.pool ? 0 : 5.2 * v.particle_random_4 * v.u * (1 - v.u));"
    "v.s = v.t < 1 ? 0.24 : (v.pool ? 0.28 : 0.09 + 0.12 * v.particle_random_3) * Math.clamp((1.53 - v.particle_age) * 4, 0, 1);"
    "v.frame = v.t < 1 ? 0 : (v.pool ? 4 : (v.u < 0.64 ? 1 : (v.u < 0.93 ? 2 : 3)));"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:venom_lob",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/venom_lob"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.1},
            "minecraft:emitter_rate_instant": {"num_particles": 36},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.6"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["((v.linked??0)?v.dx*v.t:-v.forward*Math.sin(v.h)) + v.r * Math.cos(v.a)", "v.y + (v.dy??0)*v.t", "((v.linked??0)?v.dz*v.t:v.forward*Math.cos(v.h)) + v.r * Math.sin(v.a)"],
                "rotation": "v.t < 1 ? -230 * v.t : (v.pool ? 0 : v.a + 200 * v.u)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 8 * len(ART),
                    "uv": [0, "8 * v.frame"], "uv_size": [8, 8],
                },
            },
        },
    },
}
