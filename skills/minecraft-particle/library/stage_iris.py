"""조명 조리개 · 여섯 조각으로 나뉜 발밑의 민트색 조명이 회전하며 꽃처럼 열렸다 안쪽으로 접힙니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.136}
SECONDS = 4.272
COLORS = {'b': '1e8466', 'c': '23ba7d', 'd': '68ed99', 'e': 'd7ffaf'}
TILES = [
    (3, 3, """
.ee.
dccc
ccbb
"""),
    (2, 2, """
.eed.
deedc
ccccb
.ccb.
.bb..
"""),
    (2, 2, """
.eed..
eeedc.
ddedcb
dcccbc
.ccbb.
..bb..
"""),
    (2, 1, """
....e.
..eee.
.deedc
ddedcb
dcccbc
.ccbb.
..bb..
"""),
    (2, 3, """
.e.d.
ed.c.
c..b.
.cb..
"""),
    (2, 4, """
d...c
.b...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.996-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0.312);"
    "v.d=1.413;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.b=60*v.j+91*v.e;"
    "v.x=(.207+.316*v.s)*Math.cos(v.b);"
    "v.y=.022+.002*v.j;"
    "v.z=(.207+.316*v.s)*Math.sin(v.b);"
    "v.turn=v.b-67+44*v.s-(v.yaw??0);"
    "v.frame=(v.u<0.15?0:(v.u<0.32?1:(v.u<0.46?2:(v.u<0.71?3:(v.u<0.89?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.314):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:stage_iris",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/stage_iris"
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
                "max_lifetime": "1.996-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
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
