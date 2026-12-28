"""모래 손날 · 왼손이 정면을 쓸자 작은 모래알이 낮게 휘어 나가며 발끝 높이에서 넓게 퍼집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'drift']
PREVIEW = {'width': 5.18, 'height': 3.85, 'focus_z': 1.45, 'body': True, 'floor': 0, 'every': 1.41}
SECONDS = 2.82
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea'}
TILES = [
    (2, 3, """
.de.
cba.
"""),
    (1, 2, """
.ee..
ddccb
cbba.
"""),
    (1, 2, """
..dd.
ccc.a
.ba..
"""),
    (1, 3, """
.c..b
a..a.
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
    "v.time=v.t-(.21*v.r);"
    "v.d=.64+.24*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=-.5+1.33*v.e+.52*v.sa*v.u;"
    "v.y=1.12-.93*v.u*v.u+.16*v.ca*v.s;"
    "v.z=1.02+(1.47+.5*v.q)*v.u;"
    "v.turn=v.sa*116*v.u;"
    "v.frame=(v.u<0.13?0:(v.u<0.42?1:(v.u<0.66?2:(v.u<0.82?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.68+.24*v.r):0;"
    "v.reach=(.68+.32*v.u);"
    "v.x=v.x*v.reach;"
    "v.y=1.68+(v.y-1.68)*v.reach;"
    "v.z=v.z*v.reach;"
    "v.size=v.size*v.reach;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sandglass_palm",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sandglass_palm"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.973
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 19
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.27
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
                    "texture_height": 40,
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
