"""화염 불발 · 손끝에서 불이 붙다 꺼지고 작은 재가 힘없이 흩어져 바닥으로 떨어집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.73, 'body': True, 'floor': 0, 'every': 1.79}
SECONDS = 3.58
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '68626f', 'x': '948d92'}
TILES = [
    (1, 1, """
.d.
ecb
ab.
"""),
    (1, 1, """
..d.
.edf
.deb
acb.
"""),
    (1, 1, """
..g.
.ceg
.gac
gba.
"""),
    (1, 1, """
.x..
xgg.
gak.
"""),
    (1, 2, """
.g.
g.k
"""),
    (2, 2, """
k
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.17*v.r);"
    "v.d=.92+.35*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.33+v.sa*(.09+.53*v.u*v.u);"
    "v.y=1.04+.27*v.s-.86*v.u*v.u;"
    "v.z=.9+.73*v.r*v.u;"
    "v.turn=117*v.sa*v.u;"
    "v.frame=(v.u<0.12?0:(v.u<0.29?1:(v.u<0.44?2:(v.u<0.61?3:(v.u<0.87?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.73+.26*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:coal_sneeze",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/coal_sneeze"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.573
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 11
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.65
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
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 36,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
