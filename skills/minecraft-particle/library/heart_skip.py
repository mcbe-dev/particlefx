"""심쿵 · 가슴 한쪽에 빠른 맥박이 찍히고 마지막 박자가 하트 모양으로 폴짝 튑니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.64}
SECONDS = 3.28
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9'}
TILES = [
    (2, 3, """
cbb
"""),
    (2, 2, """
.d..
.c..
cbcb
..a.
"""),
    (1, 1, """
.e...
.c...
.c...
cb.cb
..a..
..b..
"""),
    (1, 2, """
.d.d.
ecbcc
.bbb.
..a..
"""),
    (1, 1, """
.d.d.
ceccc
cbbba
.bba.
..a..
"""),
    (1, 3, """
d...c
.b.a.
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
    "v.birth=1.5-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.076+.206*v.j);"
    "v.d=v.j<2?.421:.762;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=-.014-.109*v.j-.126*v.u;"
    "v.y=1.183+(v.j<2?0:.274*v.s);"
    "v.z=0.267;"
    "v.turn=v.j<2?0:-16*v.s;"
    "v.frame=v.j<2?(v.u<.26?0:v.u<.59?1:v.u<.89?2:0):v.u<.18?1:v.u<.34?3:v.u<.68?4:v.u<.87?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.797):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:heart_skip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/heart_skip"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.5-v.emitter_age"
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
