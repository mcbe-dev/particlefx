"""머리가 꽁꽁 · 한쪽 관자놀이에 작은 눈꽃이 피어 이마 위로 결정 가지를 뻗습니다. 끝에서부터 깨진 서리가 양쪽으로 날립니다."""
from pixels import sprite, strip

TAGS = ['magic', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.173}
SECONDS = 4.346
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8'}
TILES = [
    (4, 4, """
.ed.
decb
.cc.
"""),
    (2, 3, """
d..ed..
.c.ed.d
..dedd.
eedeeee
..cdc..
.c.c.b.
"""),
    (1, 1, """
e...d...d
.d.cdc.e.
..d.d.e..
.c.edc.c.
ddeeeeedd
.c.ddc.c.
..c.c.c..
.c.bcb.c.
b...b...b
"""),
    (1, 3, """
..d...d..
.e..c....
..d..b.c.
cc....b..
.b.d.....
"""),
    (4, 4, """
.edc
dcc.
.b..
"""),
    (4, 5, """
d..b
.c..
"""),
    (3, 5, """
c...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.033-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j==0?.057:.814+.068*v.j);"
    "v.d=v.j==0?1.314:.687;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?.236-.147*v.e:.096+v.hand*(.294+.241*v.q)*v.e;"
    "v.y=v.j==0?1.753+.128*v.e:1.886+.166*v.s-.329*v.u*v.u;"
    "v.z=0.231;"
    "v.turn=v.j==0?17*v.s:v.hand*141*v.u;"
    "v.frame=v.j==0?(v.u<.14?0:v.u<.33?1:v.u<.73?2:3):v.u<.51?4:v.u<.81?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?.932:.733):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ice_thought",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ice_thought"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.273
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.033-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 84,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
