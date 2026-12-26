"""게의 옆걸음 · 갯벌을 건드린 자리에서 작은 게가 집게를 들고 옆으로 달아나다 모래에 숨습니다."""
from pixels import sprite, strip

TAGS = ['creature']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.81}
SECONDS = 3.62
COLORS = {'k': '351629', 'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'g': 'c99964', 'x': 'f4da97'}
TILES = [
    (2, 11, """
..ggggg..
.gxggggg.
"""),
    (2, 10, """
.ck..kc..
.cccccbb.
ababababa
"""),
    (1, 7, """
c.c.....c.c
.d...k...d.
.cckdddkcb.
..dccccbb..
.babbbaaba.
a.a....a..a
"""),
    (1, 7, """
.c.....c.c.
cdd..k..dd.
.cckdddkbb.
..dccccbb..
.babbbaaba.
.a.a..a.a..
"""),
    (2, 10, """
..cc..cc..
.ggdcdggg.
xggggxgggx
"""),
    (2, 11, """
.gx....gg
....g....
"""),
    (5, 12, """
x..g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.47;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=1.75*Math.clamp((v.u-.2)*1.94,0,1)-.79;"
    "v.y=0.38;"
    "v.z=.13*v.s;"
    "v.turn=0;"
    "v.frame=v.u<.1?0:v.u<.19?1:v.u<.75?2+Math.mod(Math.floor(v.u*20),2):v.u<.84?4:v.u<.96?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crab_skit",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/crab_skit"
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
                "max_lifetime": 1.67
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
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 98,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
                    ]
                }
            }
        }
    }
}
