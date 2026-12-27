"""혼불 불러내기 · 왼손을 떠난 세 무리의 도깨비불이 서로 다른 높이로 날아가 목표 둘레를 휘감습니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'glow']
PREVIEW = {'width': 5.81, 'height': 3.85, 'focus_z': 1.76, 'body': True, 'floor': 0, 'every': 2.19}
SECONDS = 4.38
COLORS = {'k': '223136', 'a': '1b5959', 'b': '168e79', 'c': '31d5a2', 'd': '95fba9', 'e': 'e7ffbd', 'f': 'fffff6'}
TILES = [
    (1, 3, """
.edc.
dcba.
"""),
    (1, 2, """
..efe.
.eddcb
ccbaa.
"""),
    (1, 3, """
.fed.
d..ba
"""),
    (1, 3, """
.e..c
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
    "v.birth=2.05-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.14+.053*v.j);"
    "v.d=0.93;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.angle=120*v.j+217*v.e;"
    "v.x=-.37*v.l+.77*Math.cos(v.angle)*v.e;"
    "v.y=1.11+.51*Math.sin(v.angle)*v.e+.31*v.s;"
    "v.z=1.23+2.16*v.e+.31*v.ca*v.s;"
    "v.turn=v.sa*38*v.e;"
    "v.frame=(v.u<0.17?0:(v.u<0.37?1:(v.u<0.63?2:(v.u<0.82?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:candle_flurry",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/candle_flurry"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 45
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.05-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 40,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            }
        }
    }
}
