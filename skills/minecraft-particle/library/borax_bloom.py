"""융제 뿌리기 · 뜨거운 철판 위에 떨어진 흰 가루가 알갱이로 녹고 그 자리에서 작은 불꽃이 핍니다."""
from pixels import sprite, strip

TAGS = ['glow', 'burst']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.76, 'every': 1.59}
SECONDS = 3.18
COLORS = {'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2', 'f': 'ffffff', 'g': 'ece5c9'}
TILES = [
    (2, 2, """
gg
g.
"""),
    (2, 2, """
g
"""),
    (1, 2, """
.gd.
dgca
"""),
    (1, 1, """
.e.
.fd
edc
ca.
"""),
    (2, 2, """
d.
.c
"""),
    (2, 2, """
b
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
    "v.time=v.t-(.32*v.q);"
    "v.d=.75+.19*v.particle_random_2;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=Math.min(1,v.u/.39);"
    "v.b=Math.max(0,(v.u-.49)/.51);"
    "v.x=.47*Math.cos(v.a)*v.e;"
    "v.y=.051+.57*(1-v.r*v.r)+.21*v.b;"
    "v.z=.25*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=v.u<.19?0:v.u<.39?1:v.u<.57?2:v.u<.74?3:v.u<.92?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.73+.28*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:borax_bloom",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/borax_bloom"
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
                "max_lifetime": 1.45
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
