"""가마 개방 · 가마 문 아래에서 위로 뜨거운 숨이 새어 나오고 숯가루가 뒤늦게 천천히 타오르다 꺼집니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.46, 'every': 1.99}
SECONDS = 3.98
COLORS = {'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2', 'g': '67444e', 'x': 'a7786a', 'y': 'c99375'}
TILES = [
    (2, 3, """
egg
dca
"""),
    (1, 2, """
.eed.
d.cbc
.bbb.
"""),
    (1, 2, """
..yx.
.x..g
yg..g
.ggg.
"""),
    (1, 2, """
y...x
..x..
.g..x
"""),
    (1, 3, """
x...g
"""),
    (3, 3, """
g
"""),
    (3, 3, """
db
aa
"""),
    (3, 3, """
e
c
"""),
    (3, 3, """
c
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
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<8?.22*v.q:.37+.23*v.q);"
    "v.d=.79+.27*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.31*Math.cos(v.a)+.21*v.u*Math.sin(240*v.u+v.a);"
    "v.y=(.98+.51*v.q)*v.u*v.u;"
    "v.z=.72*v.e+.33*v.u*v.particle_random_3;"
    "v.turn=v.a+95*v.u;"
    "v.frame=v.j<8?Math.min(5,Math.floor(v.u*6)):6+Math.min(3,Math.floor(v.u*4));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:kiln_draw",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/kiln_draw"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.85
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
                    "texture_height": 80,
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
