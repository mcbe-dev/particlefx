"""교차 스텝 · 하늘색과 분홍색 구두 자국이 서로 엇갈려 지나고 마지막에 발끝을 맞대며 멈춥니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.183}
SECONDS = 4.366
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'g': 'fa7790', 'x': 'bb3566'}
TILES = [
    (1, 1, """
.eed.
eedcd
ddccb
.ccb.
.....
.cbb.
"""),
    (1, 1, """
.ggg.
ggggx
gggxx
.gxx.
.....
.xxx.
"""),
    (1, 1, """
.ded.
eeeed
.ccd.
.....
..b..
"""),
    (1, 1, """
.ggg.
gxggx
.gxx.
.....
..x..
"""),
    (1, 3, """
d...b
..c..
"""),
    (1, 3, """
g...x
..g..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.043-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.114+.196*v.j);"
    "v.d=0.724;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*(v.i==0?.285:v.i==1?-.244:.196);"
    "v.y=.021+.002*v.j;"
    "v.z=-.248+.254*v.i+.065*v.hand;"
    "v.turn=v.hand*(v.i==1?31:-32)-(v.yaw??0);"
    "v.frame=v.u<.48?Math.mod(v.j,2):v.u<.72?2+Math.mod(v.j,2):4+Math.mod(v.j,2);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.104):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:heels_cross",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/heels_cross"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.043-v.emitter_age"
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
                    "texture_height": 48,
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
