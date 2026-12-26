"""흙탕 시야 · 강바닥에서 퍼진 고운 흙먼지가 중간 높이까지 천천히 떠오르며 시야를 가렸다가 가라앉습니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.1}
SECONDS = 6.2
COLORS = {'k': '372727', 'a': '553c2d', 'b': '715537', 'c': '876b45', 'd': 'a38a5c', 'e': 'c3a271', 'f': 'd8bc93'}
TILES = [
    (3, 4, """
.cc.
baa.
"""),
    (2, 3, """
.cddc.
bddcbb
abbaba
"""),
    (1, 3, """
.deec..
dccecd.
dcbaccb
.cabbaa
"""),
    (1, 3, """
..dec..
.cc.ed.
cb..cc.
.a..aa.
"""),
    (2, 3, """
d.c..e
....c.
b...a.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.53*v.particle_random_2);"
    "v.d=1.61+.42*v.particle_random_3;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(.14+.76*v.e)*Math.cos(v.a);"
    "v.y=.13+(.54+.69*v.q)*v.s*(1.31-.62*v.u);"
    "v.z=.81*v.e*Math.sin(v.a)+.29*v.u;"
    "v.turn=31*Math.sin(v.a+237*v.u);"
    "v.frame=(v.u<0.13?0:(v.u<0.29?1:(v.u<0.64?2:(v.u<0.83?3:4))));"
    "v.flip=v.particle_random_3<.5?1:-1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.98+.51*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:silt_blind",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/silt_blind"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 14
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 2.98
            },
            "minecraft:particle_initialization": {
                "per_update_expression": UPDATE
            },
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    "v.z*Math.cos(v.h)-v.x*Math.sin(v.h)",
                    "v.y",
                    "v.z*Math.sin(v.h)+v.x*Math.cos(v.h)"
                ],
                "rotation": "v.turn"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 50,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
