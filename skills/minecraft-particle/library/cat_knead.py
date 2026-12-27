"""고양이 꾹꾹이 · 왼발과 오른발이 두 번씩 말랑한 분홍 발바닥 자국을 찍고 마디가 서서히 떠오릅니다."""
from pixels import sprite, strip

TAGS = ['creature', 'trail']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.92}
SECONDS = 3.84
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9'}
TILES = [
    (3, 4, """
..dc.
dc..d
.c...
"""),
    (1, 3, """
..de.de..
.dcc.ccd.
dc.....dc
.c.cdc.c.
..dcccb..
..bccca..
"""),
    (1, 3, """
..de.ed..
..cc.cc..
ed.....de
cc.dcd.cc
..dcccb..
..bccca..
"""),
    (2, 4, """
..c..c..
c......c
...cb...
..baa...
"""),
    (3, 5, """
.c..c
b...a
"""),
    (4, 5, """
b.a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=1.78-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.09+.264*v.j);"
    "v.d=0.68;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*.155;"
    "v.y=.019+.052*v.u*v.u;"
    "v.z=.064*v.i;"
    "v.turn=v.hand*13-(v.yaw??0);"
    "v.frame=(v.u<0.12?0:(v.u<0.32?1:(v.u<0.58?2:(v.u<0.76?3:(v.u<0.89?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.64):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cat_knead",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cat_knead"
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
                "max_lifetime": "1.78-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 72,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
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
