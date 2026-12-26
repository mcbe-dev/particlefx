"""보라 물감 배합 · 팔레트의 붉은 점과 파란 점이 서로 꼬이듯 섞여 보라색 물감 한 덩어리가 됩니다."""
from pixels import sprite, strip

TAGS = ['orbit']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.69, 'every': 1.86}
SECONDS = 3.72
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'g': 'fc6968', 'x': 'b22949', 'y': '55b1ff', 'z': '2a4cb7'}
TILES = [
    (2, 2, """
ggg
gxx
xx.
"""),
    (2, 2, """
yyy
yzz
zz.
"""),
    (1, 2, """
.eeg.
degxc
bcccz
.bzy.
"""),
    (1, 1, """
..eed.
.edcdc
dcbbcb
bcbbaa
.abca.
"""),
    (1, 2, """
.ee..c
d..bb.
..bca.
"""),
    (2, 3, """
d..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.72-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(0.12);"
    "v.d=1.37;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=.33*Math.max(0,1-v.u*1.9);"
    "v.x=v.hand*v.r*Math.cos(580*v.u);"
    "v.y=.019+.002*v.j;"
    "v.z=v.hand*v.r*Math.sin(580*v.u);"
    "v.turn=0-(v.yaw??0);"
    "v.frame=v.u<.36?v.j:v.u<.52?2:v.u<.82?3:v.u<.94?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mix_paint",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mix_paint"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.72-v.emitter_age"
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
