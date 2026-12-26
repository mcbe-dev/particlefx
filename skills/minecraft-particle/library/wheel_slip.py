"""물레 흙물 · 회전하는 물레 가장자리에서 묽은 흙방울이 접선 방향으로 튀어 바닥에 짧게 번집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'burst']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.15}
SECONDS = 4.3
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0', 'g': 'd6b39b', 'x': 'f6ddbd'}
TILES = [
    (2, 3, """
gdc
cba
"""),
    (3, 3, """
xg
dc
"""),
    (3, 3, """
db
cb
"""),
    (3, 3, """
c
b
"""),
    (1, 2, """
.ed..
dcdca
baacc
"""),
    (1, 3, """
b..d.
.ca..
"""),
    (2, 3, """
b..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.01-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.096*v.j);"
    "v.d=.71+.17*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=64*v.j;"
    "v.r=Math.min(1,v.u/.69);"
    "v.l=(.41+.63*v.q)*v.r;"
    "v.x=.28*Math.cos(v.b)-v.l*Math.sin(v.b);"
    "v.y=.61+.18*Math.sin(180*v.r)-.54*v.r*v.r;"
    "v.z=.28*Math.sin(v.b)+v.l*Math.cos(v.b);"
    "v.turn=v.u<.69?70*v.r:0;"
    "v.frame=(v.u<0.14?0:(v.u<0.3?1:(v.u<0.51?2:(v.u<0.69?3:(v.u<0.77?4:(v.u<0.9?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wheel_slip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wheel_slip"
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
                "max_lifetime": "2.01-v.emitter_age"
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
