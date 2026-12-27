"""연쇄 번개 사격 · 손끝을 떠난 번개가 왼쪽 첫 지점과 오른쪽 두 번째 지점을 지그재그로 잇고 전방으로 파고듭니다."""
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 6.16, 'height': 3.85, 'focus_z': 1.92, 'body': True, 'floor': 0, 'every': 1.97}
SECONDS = 3.94
COLORS = {'k': '152645', 'a': '283978', 'b': '3960b2', 'c': '448fea', 'd': '6adffd', 'e': 'c5fbff', 'f': 'ffffff'}
TILES = [
    (2, 2, """
..e.
.dc.
ccb.
"""),
    (1, 2, """
...fe
.edd.
dcba.
"""),
    (1, 3, """
..ed.
cc..b
"""),
    (2, 3, """
e..c
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.83-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,10);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.13+.06*v.j);"
    "v.d=0.87;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.x=.31*v.l-.93*Math.sin(361*v.u)*v.s;"
    "v.y=1.19+.29*v.sa*v.s+.21*v.u;"
    "v.z=1.19+2.74*v.u;"
    "v.turn=37*Math.cos(549*v.u);"
    "v.frame=(v.u<0.14?0:(v.u<0.39?1:(v.u<0.61?2:(v.u<0.82?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:chain_spark_lane",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/chain_spark_lane"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.573
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 33
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.83-v.emitter_age"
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
