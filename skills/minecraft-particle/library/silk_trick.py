"""손수건 뽑기 · 소매 끝에서 색색의 손수건이 매듭을 따라 연이어 뽑혀 길게 늘어집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.98}
SECONDS = 3.96
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'g': '2b7f97', 'x': '53dbdf', 'y': 'fecc38', 'z': 'ffff90'}
TILES = [
    (2, 2, """
da
"""),
    (1, 1, """
ecb
edcc
.cca
.aa.
"""),
    (1, 1, """
gxg
xgxx
.xgg
.gg.
"""),
    (1, 1, """
zzy
yyzz
.zyy
.yy.
"""),
    (1, 2, """
b..c
..a.
"""),
    (2, 2, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.84-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.09+.098*v.j);"
    "v.d=1.58-.094*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.41+.28*Math.sin(v.j*43)*v.e;"
    "v.y=.9+.19*(7-v.j)*Math.min(1,1.64*v.e);"
    "v.z=.46+.056*v.j;"
    "v.turn=18*Math.sin(v.j*43);"
    "v.frame=v.u<.07?0:v.u<.81?1+Math.mod(v.j,3):v.u<.95?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:silk_trick",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/silk_trick"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.84-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 36,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
