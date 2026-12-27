"""갈팡질팡 회오리 · 귀 위에서 꼬인 푸른 바람이 위아래로 흔들리며 옆으로 퍼지고 맨 아래의 꼬리가 양쪽으로 풀립니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.72}
SECONDS = 3.44
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8'}
TILES = [
    (4, 6, """
eddd.
.cccb
"""),
    (3, 5, """
.eedddc.
d.....cc
.ddcccb.
..ccb...
"""),
    (1, 4, """
...eedddc..
.ee.....db.
dc....dccb.
.ccdddcb...
..edddc....
....cb.....
"""),
    (1, 3, """
...eedddc...
.ee......db.
dc.......cb.
.ccddedccb..
....ccdc....
..edcbb.....
....cd......
.....b......
"""),
    (2, 4, """
.dd...cd.
d......bc
.cb..dc..
...cb....
..cd.....
"""),
    (4, 6, """
d....c
..bc..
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
    "v.d=1.382;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.167*Math.sin(1049*v.u);"
    "v.y=2.117+.097*Math.sin(717*v.u);"
    "v.z=0.018;"
    "v.turn=23*Math.cos(1051*v.u);"
    "v.frame=(v.u<0.16?0:(v.u<0.32?1:(v.u<0.53?2:(v.u<0.74?3:(v.u<0.87?4:5)))));"
    "v.flip=Math.sin(v.u*2054)>0?1:-1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.108):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:fluster_wind",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/fluster_wind"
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
                "max_lifetime": 1.58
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
                    "texture_height": 84,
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
