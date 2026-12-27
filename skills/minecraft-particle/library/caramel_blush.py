"""설탕 캐러멜화 · 팬에 고르게 뿌린 흰 설탕이 열을 받은 가운데부터 녹아 황갈색으로 변하고 마지막에 작은 기포가 터집니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.76, 'every': 2.31}
SECONDS = 4.62
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3'}
TILES = [
    (2, 2, """
ff.f
eef.
.ee.
"""),
    (1, 2, """
.fed.
fefee
eddec
"""),
    (1, 2, """
.edd.
ddedc
dcccb
.bba.
"""),
    (1, 2, """
.edc.
db.bc
d..bb
.baa.
"""),
    (1, 2, """
.e..d
db..c
.bbb.
"""),
    (1, 3, """
dc.c.
.ba..
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.17-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.09+.071*v.j);"
    "v.d=1.39-.034*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.061*v.j*Math.cos(v.a);"
    "v.y=.019+.001*v.j;"
    "v.z=.061*v.j*Math.sin(v.a);"
    "v.turn=v.a-(v.yaw??0);"
    "v.frame=v.u<.16?0:v.u<.28?1:v.u<.49?2:v.u<.62?3:v.u<.76?4:v.u<.91?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:caramel_blush",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/caramel_blush"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.17-v.emitter_age"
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
                    "0.25*v.size",
                    "0.25*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 56,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
