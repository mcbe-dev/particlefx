"""차원문 착륙 · 작은 틈에서 튀어나온 푸른빛이 양옆으로 빠르게 번지면서 바닥의 돌을 밀어냅니다."""
# Spawn at the exact surface impact coordinates.
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 4.4, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.94}
SECONDS = 3.88
COLORS = {'k': '152645', 'a': '283978', 'b': '3960b2', 'c': '448fea', 'd': '6adffd', 'e': 'c5fbff', 'f': 'ffffff', 'g': '5c4f4b', 'x': '9d7660', 'y': 'cc9f72'}
TILES = [
    (2, 4, """
.efe.
ddcba
"""),
    (1, 4, """
.eedcba
dccba..
"""),
    (2, 4, """
.yxg.
xgga.
"""),
    (3, 4, """
.xg.
ga..
"""),
    (4, 4, """
b
"""),
    (4, 4, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.8-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.time=v.t-(.14+.107*v.i);"
    "v.d=0.64;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.stone=Math.mod(v.i,2);"
    "v.x=v.hand*(.14+.171*v.i+.28*v.e);"
    "v.y= .147+(.27+.43*v.stone)*v.s;"
    "v.z=.36*v.ca*v.e;"
    "v.turn=v.hand*(12+134*v.stone*v.u);"
    "v.frame=v.stone>0?(v.u<.43?2:(v.u<.73?3:5)):(v.u<.17?0:(v.u<.54?1:4));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rift_ripple",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rift_ripple"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.8-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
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
                }
            }
        }
    }
}
