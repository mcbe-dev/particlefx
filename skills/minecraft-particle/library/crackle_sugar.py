"""톡톡 사탕 · 한입 머금은 뒤 입술 근처에서 청록색과 분홍색 불티가 예측하기 어려운 박자로 터집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.78}
SECONDS = 3.56
COLORS = {'c': '23ba7d', 'd': '68ed99', 'e': 'd7ffaf', 'f': 'fffff6', 'g': 'ff6ea0', 'x': 'ffd0e4'}
TILES = [
    (2, 2, """
d
e
"""),
    (1, 1, """
.e.
efe
.e.
"""),
    (1, 2, """
e.d
..c
"""),
    (2, 2, """
c
"""),
    (2, 2, """
g
x
"""),
    (1, 1, """
.x.
xfx
.x.
"""),
    (1, 2, """
x.g
..g
"""),
    (2, 2, """
g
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
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.08+.97*v.particle_random_2);"
    "v.d=.23+.17*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.12*Math.cos(v.a)+.29*v.e*Math.cos(v.a);"
    "v.y=1.47+.26*v.e*Math.sin(v.a);"
    "v.z=.28+.24*v.u*v.particle_random_3;"
    "v.turn=v.a+130*v.u;"
    "v.frame=(v.j<10?0:4)+Math.min(3,Math.floor(4*v.u));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.61+.26*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crackle_sugar",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/crackle_sugar"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.673
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 13
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.64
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
                    "texture_height": 48,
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
