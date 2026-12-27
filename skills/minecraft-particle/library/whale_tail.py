"""고래 꼬리치기 · 큰 꼬리로 물을 내리친 자리에서 넓은 부채꼴 물보라가 뒤로 밀려나며 가운데가 갈라집니다."""
# Spawn at the exact surface impact coordinates.
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 4.68, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.88}
SECONDS = 3.76
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (2, 4, """
.eedc.
dcbaaa
"""),
    (1, 3, """
.feeed.
eeddcba
ddcbaa.
"""),
    (1, 4, """
.ef..d
ed...ca
"""),
    (3, 4, """
c..b
"""),
    (4, 4, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.16*v.r);"
    "v.d=.86+.43*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=1.57*v.sa*v.e;"
    "v.y= .156+(.64+.93*v.q)*v.s;"
    "v.z= .31-1.01*v.u-.41*v.ca*v.e;"
    "v.turn=v.sa*(31+71*v.u);"
    "v.frame=(v.u<0.14?0:(v.u<0.31?1:(v.u<0.51?2:(v.u<0.81?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.24+.21*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:whale_tail",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/whale_tail"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.74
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
                    "texture_height": 50,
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
