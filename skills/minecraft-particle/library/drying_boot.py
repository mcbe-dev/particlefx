"""젖은 장화 자국 · 물에서 뭍으로 올라오면 장화 밑창 무늬가 왼발과 오른발에 번갈아 남았다가 점차 마릅니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 4.56, 'height': 3.85, 'focus_z': 1.13, 'body': True, 'floor': 0, 'every': 2.67}
SECONDS = 5.34
COLORS = {'k': '15283c', 'a': '23425c', 'b': '326481', 'c': '5393ab', 'd': '8bc3d3', 'e': 'bdefef'}
TILES = [
    (2, 3, """
.dcc.
dcbbd
caaab
.aaa.
"""),
    (2, 1, """
.dcbb.
cbabb.
baabb.
.bbba.
......
.bbb..
.aaa..
"""),
    (2, 1, """
.cbb.
cabba
bacbb
.aba.
.....
.aaa.
.aab.
"""),
    (2, 2, """
.ab..
..bb.
a..ab
..b..
.....
.aa..
"""),
    (2, 4, """
b...a
..a..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.55-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.1+.195*v.j);"
    "v.d=1.48-.07*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.166*v.hand;"
    "v.y=.023;"
    "v.z=.33+.489*v.j;"
    "v.turn=90-v.h-9*v.hand;"
    "v.frame=(v.u<0.09?0:(v.u<0.31?1:(v.u<0.62?2:(v.u<0.87?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03-.055*v.j):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:drying_boot",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/drying_boot"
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
                "max_lifetime": "2.55-v.emitter_age"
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
                    "texture_height": 50,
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
