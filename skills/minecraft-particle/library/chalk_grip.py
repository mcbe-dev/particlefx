"""초크 털기 · 손바닥을 부딪칠 때 모인 흰 가루가 손 사이에서 퍼지고 작은 덩어리만 묵직하게 떨어집니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.3}
SECONDS = 2.6
COLORS = {'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0'}
TILES = [
    (2, 3, """
ed.
ddb
"""),
    (1, 2, """
.eed.
deeea
.dccb
"""),
    (1, 2, """
e.de..
.e..d.
d.cbd.
.d.b..
"""),
    (1, 3, """
d..d.
..b..
"""),
    (3, 3, """
d
"""),
    (3, 3, """
c
b
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.12+.083*v.q);"
    "v.d=.57+.17*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=(.08+.61*v.e)*Math.cos(v.a);"
    "v.y=1.14+(v.j<5?-.78*v.u*v.u:.3*v.e+.23*v.u*Math.sin(v.a));"
    "v.z=.36+.53*v.e*v.particle_random_2;"
    "v.turn=v.a+62*v.u;"
    "v.frame=v.j<5?(v.u<.74?5:6):Math.min(4,Math.floor(v.u*5));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.67+.29*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:chalk_grip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/chalk_grip"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 16
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.16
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
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 56,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            }
        }
    }
}
