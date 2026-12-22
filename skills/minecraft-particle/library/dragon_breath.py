"""A cone of rolling fire, glowing cinders and soot. Emit at the feet with variable.yaw."""
from pixels import sprite, strip

TAGS = ["cloud", "trail", "glow"]
PREVIEW = {"every": 1.85, "width": 7.45, "height": 3.9, "floor": 0, "body": True}
SECONDS = 5.55
SIDE = 10
PALETTE = {"w": "fff9b2", "y": "ffda39", "a": "ff9b28", "o": "e4531a", "r": "a73123", "d": "542e35", "s": "645157", "h": "967063"}

FLAMES = [
    ["", "", "....yy....", "...ywwy...", "..ywwwwy..", "..aywwya..", "...ayya...", "....aa...."],
    ["....y.....", "....yy....", "...ywy..a.", ".a.ywyy.a.", ".aywwwyya.", ".ywwwwwwy.", ".aywwwwya.", "..aywwya..", "...oaao..."],
    ["..a....a..", "..ya..aa..", "..yyaaay..", ".aywyyyya.", ".ayywwwyao", "oaywwwyyao", "oayywyyaao", ".oayyyyao.", "..oaaaao..", "...oooo..."],
    ["......o...", "..a..oa...", ".oa.aa..o.", ".ayaay.oa.", "oaayyyaaa.", "oayyyyaaar", "oaaaya.aor", ".oaaa.aor.", ".rooooor..", "...rrr...."],
    ["...o......", ".oo...or..", ".oao..oor.", "rooa.aaor.", "roa...aoor", "doo...oor.", ".ro...oro.", ".drooorr..", "..drrrd..."],
    ["", "...h..s...", "..hhsssh..", ".hssoosss.", ".sso..oss.", "dss....ssd", ".ss...rsd.", "..dssssdd.", "....ddd..."],
    ["...s......", ".....ss...", "..s....s..", ".sd.......", ".......sd.", "..d....d..", "....sd...."],
    ["", "", "", "....wy....", "....ya....", "....ao...."],
]


def texture():
    return strip([sprite(rows, PALETTE) for rows in FLAMES], SIDE, SIDE)


UPDATE = (
    "v.birth = 1.73 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.a = 90 + (v.yaw ?? 0);"
    "v.u = Math.clamp(v.particle_age / (0.61 + 0.22*v.particle_random_3),0,1);"
    "v.ray = 360*v.particle_random_1;"
    "v.spark = v.particle_random_4 < 0.32;"
    "v.r = (v.spark ? 1.12 : 0.85) * v.u * Math.sqrt(v.particle_random_2);"
    "v.x = 0.68 + 2.67*v.u;"
    "v.z = 0.19*(1-v.u) + v.r*Math.cos(v.ray);"
    "v.y = 1.28 - 0.65*v.u + v.r*Math.sin(v.ray) + 0.61*v.u*v.u*v.u;"
    "v.s = (v.spark ? 0.17 : 0.076 + 0.32*v.u) * Math.clamp(Math.min(v.u*12, (1-v.u)*4),0,1);"
    "v.tile = v.spark ? 7 : Math.min(6, Math.floor(7*v.u));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dragon_breath",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/dragon_breath"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.84},
            "minecraft:emitter_rate_steady": {"spawn_rate": 103, "max_particles": 88},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.73 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.x * Math.cos(v.a) - v.z * Math.sin(v.a)", "v.y", "v.x * Math.sin(v.a) + v.z * Math.cos(v.a)"],
                "rotation": "v.spark ? v.ray : 22*Math.sin(350*v.u + v.ray)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 8,
                    "uv": [0, "10 * v.tile"], "uv_size": [SIDE, SIDE],
                },
            },
        },
    },
}
