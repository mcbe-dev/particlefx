"""중간 기록 통과 · 발밑의 출발점에서 초록빛 꺾쇠 세 개가 전방으로 연달아 달리고 마지막 표식은 한 번 금빛으로 변합니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 5.29, 'height': 3.85, 'focus_z': 1.51, 'body': True, 'floor': 0, 'every': 1.81}
SECONDS = 3.62
COLORS = {'b': '1e8466', 'c': '23ba7d', 'd': '68ed99', 'e': 'd7ffaf', 'f': 'fffff6', 'g': 'f0a228', 'x': 'ffdf71'}
TILES = [
    (1, 2, """
..ec.
.dc..
cb...
"""),
    (1, 2, """
...ee
.eed.
edc..
cb...
"""),
    (1, 2, """
...fe
..ed.
.dc..
cb...
"""),
    (1, 2, """
...xx
..xg.
.gg..
gg...
"""),
    (1, 3, """
.e..c
b....
"""),
    (3, 3, """
e
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.67-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.12+.189*v.i);"
    "v.d=0.82;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*.147;"
    "v.y=0.031;"
    "v.z=.43+.48*v.i+1.66*v.e;"
    "v.turn=0-(v.yaw??0);"
    "v.frame=v.u<.11?0:v.u<.47?1:v.u<.78?(v.i==2?3:2):v.u<.89?4:5;"
    "v.flip=-v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:checkpoint_rush",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/checkpoint_rush"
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
                "max_lifetime": "1.67-v.emitter_age"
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
