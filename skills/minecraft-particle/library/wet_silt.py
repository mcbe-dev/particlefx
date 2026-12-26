"""젖은 흙탕물 · 발앞에서 튄 흙탕물이 위로 부챗살처럼 퍼졌다가 끈끈한 진흙 방울로 내려옵니다."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = {'width': 5.1, 'height': 3.85, 'focus_z': 1.42, 'body': True, 'floor': 0, 'every': 1.7}
SECONDS = 3.4
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea', 'g': '8db8c1', 'x': 'c4e2e2'}
TILES = [
    (2, 2, """
..x.
ggdb
.ab.
"""),
    (1, 2, """
...x.
..gcg
.gcca
cba..
"""),
    (1, 2, """
.gdg.
gdbb.
.cba.
"""),
    (2, 2, """
.d.
dcb
.ba.
"""),
    (3, 3, """
.a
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
    "v.time=v.t-(.15*v.r);"
    "v.d=.66+.51*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.sa*(.21+1.23*v.u);"
    "v.y=.13+(.43+1.1*v.q)*v.s;"
    "v.z=1.13+1.25*v.e+.5*v.ca*v.u;"
    "v.turn=(44-78*v.e)*v.sa;"
    "v.frame=(v.u<0.16?0:(v.u<0.49?1:(v.u<0.67?2:(v.u<0.91?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.8+.35*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wet_silt",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wet_silt"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.923
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.56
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
