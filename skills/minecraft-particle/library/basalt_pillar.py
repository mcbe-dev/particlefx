"""용암 솟구침 · 땅이 벌어진 자리에서 검은 돌과 용암 줄기가 솟구치고 묵직한 돌이 먼저 떨어집니다."""
# Spawn at the exact surface impact coordinates.
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.67}
SECONDS = 3.34
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '332839', 'x': '5c4547', 'y': '8f6458'}
TILES = [
    (1, 2, """
.dxx.
cxgga
gkaa.
"""),
    (1, 2, """
.yxx.
xggaa
.aka.
"""),
    (2, 3, """
.xg
gk
"""),
    (1, 2, """
...e.
.fed.
ddcb.
cca..
"""),
    (2, 2, """
.dc.
edc
.ba.
"""),
    (3, 3, """
.g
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
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.17*v.r);"
    "v.d=v.r<.4?.74:1.08;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.21*v.sa+(.37+.39*v.q)*v.sa*v.e;"
    "v.y= .124+(v.r<.4?.83+v.q*.4:1.02+v.q*1.08)*v.s;"
    "v.z=.63*v.ca*v.e;"
    "v.turn=v.r<.4?v.sa*285*v.u:41*v.sa*v.e;"
    "v.frame=v.r<.4?(v.u<.14?0:(v.u<.56?1:(v.u<.84?2:5))):(v.u<.5?3:(v.u<.81?4:6));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1+.31*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:basalt_pillar",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/basalt_pillar"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 22
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.53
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
