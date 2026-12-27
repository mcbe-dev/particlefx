"""혼이 쏙 빠짐 · 벌어진 입에서 눈과 꼬리가 달린 작은 혼이 비집고 나와 입가를 돌아보고 위로 빠르게 달아납니다."""
from pixels import sprite, strip

TAGS = ['creature', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.0}
SECONDS = 4.0
COLORS = {'k': '142137', 'a': '2b4466', 'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'f': 'ffffff'}
TILES = [
    (2, 4, """
.edc.
cbba.
"""),
    (2, 3, """
.eed.
edddb
.cccb
..cb.
"""),
    (2, 2, """
.eedc.
eefddc
dakdac
dccccc
.cbbcc
....cb
"""),
    (1, 1, """
..eee..
.efeedd
dakdakc
deeddcc
dcddcc.
.dcc...
..cbb..
"""),
    (1, 2, """
.eee...
deeed..
dccbcb.
.ccccb.
..cdcb.
.dc....
"""),
    (2, 3, """
e..d.
..c..
.b..b
"""),
    (2, 4, """
d...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.657;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=Math.max(0,3*v.u-2);"
    "v.x=-.058-.512*v.e+.094*Math.sin(v.u*547);"
    "v.y=1.444+.443*v.e+.586*v.r*v.r;"
    "v.z=0.322;"
    "v.turn=22*Math.cos(561*v.u);"
    "v.frame=(v.u<0.13?0:(v.u<0.21?1:(v.u<0.37?2:(v.u<0.72?3:(v.u<0.84?4:(v.u<0.93?5:6))))));"
    "v.flip=v.u<.56?-1:1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.821):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:faint_soul",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/faint_soul"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.86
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
                    "texture_height": 70,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            }
        }
    }
}
