"""팬 뒤집기 · 팬 중앙에서 당근과 푸른 채소 조각이 뒤집힌 뒤 원래 팬으로 떨어집니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.6, 'every': 1.15}
SECONDS = 2.3
COLORS = {'a': '335630', 'b': '628b30', 'c': '9cbd3c', 'd': 'c9e64b', 'e': 'feffc1', 'g': 'e84c1a', 'x': 'f99524', 'y': 'f5c44e'}
TILES = [
    (1, 1, """
dcd
cba
aa.
"""),
    (1, 1, """
deb.
ccba
.ba.
"""),
    (2, 1, """
.c
bb
a.
"""),
    (1, 1, """
yxx
xgg
gga
"""),
    (1, 1, """
.yy.
yxxg
.gga
"""),
    (2, 2, """
xg
g.
"""),
    (2, 2, """
a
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
    "v.time=v.t-(.11*v.q);"
    "v.d=.54+.2*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(.08+.36*v.s)*Math.cos(v.a);"
    "v.y=(.51+.45*v.q)*v.s;"
    "v.z=.19*Math.sin(v.a)+.26*v.s;"
    "v.turn=v.a+380*v.u;"
    "v.frame=v.u>.9?(v.j<10?6:7):(v.j<10?0:3)+Math.mod(Math.floor(v.u*8),3);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:skillet_toss",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/skillet_toss"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.01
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
