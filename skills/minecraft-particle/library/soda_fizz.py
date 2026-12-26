"""탄산 따르기 · 잔 바닥에서 작은 기포가 쉴 새 없이 올라가며 수면에 닿을 때마다 거품 테두리가 갈라집니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.56, 'every': 2.63}
SECONDS = 5.26
COLORS = {'a': '2b4466', 'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'f': 'ffffff'}
TILES = [
    (3, 3, """
dc
cb
"""),
    (2, 2, """
.ee.
ecbb
.ba.
"""),
    (2, 2, """
.ed.
e..b
d..c
.ba.
"""),
    (2, 2, """
.fe.
e..c
.b.b
"""),
    (1, 2, """
ed..c
b...c
..b..
"""),
    (2, 3, """
e..b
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
    "v.birth=2.49-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.112*v.j);"
    "v.d=.72+.21*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(.111+.037*v.s)*Math.cos(v.a)+.046*Math.sin(440*v.u);"
    "v.y=.051+.62*Math.min(1,v.u/.72);"
    "v.z=.11*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.19?0:(v.u<0.47?1:(v.u<0.72?2:(v.u<0.79?3:(v.u<0.85?4:(v.u<0.93?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.37+.28*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:soda_fizz",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/soda_fizz"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.49-v.emitter_age"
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
