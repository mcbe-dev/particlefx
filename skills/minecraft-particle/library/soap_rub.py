"""비누 거품 · 두 손이 맞닿는 가슴 아래에서 거품이 뭉치고 손을 비비는 박자에 맞춰 작은 비눗방울이 위로 떠오릅니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.28}
SECONDS = 4.56
COLORS = {'a': '2b4466', 'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'f': 'ffffff', 'g': 'f1bede'}
TILES = [
    (3, 3, """
de
cb
"""),
    (2, 2, """
.ee.
efec
.ddb
"""),
    (1, 2, """
.fege.
efeddd
dedcc.
.cca..
"""),
    (1, 2, """
.ed..
ed.gc
d..cb
.dbb.
"""),
    (1, 2, """
e...g
....
.c.b
"""),
    (2, 3, """
g..c
"""),
    (3, 3, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.14-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,10);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<5?.09+.069*v.j:.43+.108*(v.j-5));"
    "v.d=v.j<5?1.34-.048*v.j:.81+.14*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.j<5?.147*Math.cos(v.a)+.094*Math.sin(v.t*1320):.46*v.hand*v.e;"
    "v.y=v.j<5?.99+.096*Math.sin(v.a):1.02+.81*v.u*v.u;"
    "v.z=.47+.15*v.q;"
    "v.turn=0;"
    "v.frame=v.j<5?(v.u<.13?0:v.u<.76?1+Math.mod(Math.floor(v.u*13),2):v.u<.93?4:6):v.u<.16?0:v.u<.74?3:v.u<.93?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.65+.32*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:soap_rub",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/soap_rub"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.573
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 33
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.14-v.emitter_age"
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
