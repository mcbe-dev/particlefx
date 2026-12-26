"""팁 던지기 · 손끝의 동전 한 닢이 세로로 돌면서 앞으로 날아가 탁자 위에서 두 번 튕기고 눕습니다."""
from pixels import sprite, strip

TAGS = ['trail', 'icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.82, 'body': True, 'floor': 0, 'every': 1.57}
SECONDS = 3.14
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be'}
TILES = [
    (1, 1, """
..ed.
.eddb
ecdca
bdcba
.baa.
"""),
    (3, 2, """
ed
db
cb
aa
"""),
    (3, 2, """
e
c
c
b
"""),
    (2, 3, """
eddc
ccba
"""),
    (1, 3, """
eeddc
bbbba
"""),
    (2, 3, """
d.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.23;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=Math.min(1,v.u/.53);"
    "v.b=Math.clamp((v.u-.53)/.38,0,1);"
    "v.x=.4-.27*v.u;"
    "v.y=.81+.19*(1-v.r)+.64*Math.sin(180*v.r)+.23*Math.abs(Math.sin(360*v.b))*(1-v.b);"
    "v.z=.39+1.22*v.e;"
    "v.turn=v.u<.53?325*v.u:0;"
    "v.frame=v.u<.53?Math.mod(Math.floor(v.u*19),3):v.u<.76?3:v.u<.93?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:coin_tip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/coin_tip"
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
                "max_lifetime": 1.43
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
                    "texture_height": 48,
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
