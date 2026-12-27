"""무릎으로 착지 · 무릎이 바닥에 닿는 순간 두 갈래로 먼지가 밀리고 바로 앞에 손을 짚은 자리만 작게 한 번 더 터집니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.39}
SECONDS = 2.78
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0'}
TILES = [
    (2, 3, """
ddc
cba
"""),
    (1, 2, """
.eed.
decca
cbaa.
"""),
    (1, 2, """
.edd..
db..ca
.cccba
"""),
    (1, 3, """
e..c..
...b.a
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
    "v.birth=1.25-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.083+.061*v.i+(v.i>2?.147:0));"
    "v.d=v.i>2?.39:.63;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(v.i>2?.31+.23*v.e:.15+.68*v.e);"
    "v.y=.073+.19*v.s*v.q;"
    "v.z=v.i>2?.67+.29*v.e:.18+.088*v.i;"
    "v.turn=v.hand*33*v.e;"
    "v.frame=v.u<.16?0:v.u<.36?1:v.u<.54?2:v.u<.73?3:v.u<.9?4:5;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.i>2?.73:1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:collapse_dust",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/collapse_dust"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.25-v.emitter_age"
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
                    "texture_height": 48,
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
