"""안전 칸 도착 · 착지한 칸의 네 모서리만 민트색으로 밝아지고 금빛이 차례로 꺾인 부분을 지나갑니다."""
from pixels import sprite, strip

TAGS = ['glow', 'structure']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.96}
SECONDS = 3.92
COLORS = {'a': '15514c', 'b': '1e8466', 'c': '23ba7d', 'd': '68ed99', 'e': 'd7ffaf', 'f': 'fffff6', 'g': 'de9023', 'x': 'fff05e'}
TILES = [
    (2, 2, """
de
d.
"""),
    (1, 1, """
eddd
db..
d...
d...
"""),
    (1, 1, """
fedd
ec..
dc..
db..
"""),
    (1, 1, """
xgdd
gc..
d...
d...
"""),
    (1, 1, """
gxxd
x...
x...
d...
"""),
    (1, 1, """
d..e
...d
....
c..a
"""),
    (1, 2, """
d..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.82-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0.216);"
    "v.d=1.32;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=45+90*v.j;"
    "v.x=.532*Math.cos(v.b);"
    "v.y=0.023;"
    "v.z=.532*Math.sin(v.b);"
    "v.turn=v.b-135-(v.yaw??0);"
    "v.frame=v.u<.09?0:v.u<.19?1:v.t<.49+.168*v.j?2:v.t<.59+.168*v.j?3:v.u<.81?4:v.u<.93?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hop_square",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hop_square"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.82-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 42,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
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
