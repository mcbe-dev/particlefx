"""앞치마 물감 · 붓을 턴 사람의 앞치마에 빨강과 노랑 물감이 튀고 몇 줄은 아래로 흘러내립니다."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.03}
SECONDS = 4.06
COLORS = {'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2'}
TILES = [
    (3, 3, """
d
c
"""),
    (2, 2, """
ccd
cbb
.b.
"""),
    (1, 2, """
.cb..
ccbb.
.bb..
.a...
"""),
    (3, 1, """
cd
cb
b.
b.
a.
"""),
    (2, 2, """
.c.
...
.a.
"""),
    (3, 3, """
b
"""),
    (3, 3, """
ed
dc
"""),
    (2, 2, """
edd
dcc
.c.
"""),
    (3, 2, """
d
c
c
"""),
    (3, 3, """
.d
c.
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.89-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.064*v.j);"
    "v.d=.81+.4*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.19*Math.sin(v.a);"
    "v.y=.7+.52*v.q-.21*v.u*v.u;"
    "v.z=.23+.39*(1-v.e)*(1-v.e);"
    "v.turn=0;"
    "v.frame=v.hand==1?Math.min(5,Math.floor(6*v.u)):6+Math.min(4,Math.floor(5*v.u));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.63):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:smock_stain",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/smock_stain"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.89-v.emitter_age"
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
                    "texture_height": 88,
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
