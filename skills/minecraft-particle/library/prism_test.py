"""분광 검사 · 유리 표면의 가는 백색 선이 앞으로 빠져나가며 빨강·노랑·청록·파랑·보라의 다섯 갈래로 갈라집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.92, 'every': 1.83}
SECONDS = 3.66
COLORS = {'d': '99e2e8', 'e': 'd4fcf8', 'f': 'ffffff', 'g': 'fb5559', 'x': 'ffdf62', 'y': '38edbf', 'z': '44aafa', 'i': 'cf7ffe'}
TILES = [
    (2, 1, """
f
e
e
f
"""),
    (2, 1, """
gg
gg
g.
g.
"""),
    (2, 1, """
xx
xx
x.
x.
"""),
    (2, 1, """
yy
yy
y.
y.
"""),
    (2, 1, """
zz
zz
z.
z.
"""),
    (2, 1, """
ii
ii
i.
i.
"""),
    (1, 2, """
d.e.
..d.
"""),
    (2, 2, """
e
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.69-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0.27);"
    "v.d=1.12;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.b=(v.j-2)*14*Math.clamp((v.u-.16)*4,0,1);"
    "v.r=.13+1.42*v.e;"
    "v.x=v.r*Math.sin(v.b);"
    "v.y=.022+.001*v.j;"
    "v.z=v.r*Math.cos(v.b);"
    "v.turn=0-v.b-(v.yaw??0);"
    "v.frame=v.u<.23?0:v.u<.79?1+v.j:v.u<.92?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.09):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:prism_test",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/prism_test"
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
                "max_lifetime": "1.69-v.emitter_age"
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
                    "texture_height": 48,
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
