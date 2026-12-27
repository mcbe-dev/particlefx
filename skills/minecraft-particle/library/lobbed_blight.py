"""암흑 박격 · 오른손에서 검은 덩이가 비스듬히 치솟으며 전방 위에서 여러 가닥으로 흩어져 내려꽂힙니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 6.15, 'height': 3.85, 'focus_z': 1.92, 'body': True, 'floor': 0, 'every': 1.89}
SECONDS = 3.78
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff'}
TILES = [
    (2, 4, """
.edcb.
cbaaak
"""),
    (1, 4, """
.dccba.
cbbaakk
"""),
    (2, 4, """
.ed..c
d..baa
"""),
    (2, 4, """
.c..b
"""),
    (4, 4, """
a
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
    "v.time=v.t-(.23*v.r);"
    "v.d=.84+.33*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.rain=Math.max(0,2*v.u-1);"
    "v.x=.43*v.l+1.19*v.sa*v.rain;"
    "v.y=1.13+1.14*v.s-.93*v.u*v.u;"
    "v.z=1.09+2.41*v.e+.37*v.ca*v.rain;"
    "v.turn=v.sa*173*v.u;"
    "v.frame=(v.u<0.17?0:(v.u<0.38?1:(v.u<0.57?2:(v.u<0.81?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lobbed_blight",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/lobbed_blight"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.873
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 17
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.75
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
