"""산화막 벗겨짐 · 모루 위의 타격점에서 검붉은 쇳비늘이 갈라져 날아가며 뒤집힐 때마다 붉은 속이 잠깐씩 드러납니다."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.82, 'every': 1.32}
SECONDS = 2.64
COLORS = {'k': '351629', 'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2', 'g': '413144', 'x': '635168'}
TILES = [
    (1, 1, """
ggx
xkb
ka.
"""),
    (1, 1, """
.dc.
aabk
ggg.
"""),
    (1, 2, """
aggg
xkk.
"""),
    (1, 2, """
edb
caa
"""),
    (2, 2, """
ga
kk
"""),
    (2, 2, """
g.
.k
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
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.074*v.q);"
    "v.d=.55+.29*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(.51+.48*v.particle_random_3)*v.e*Math.cos(v.a);"
    "v.y=(.19+.45*v.q)*v.s-.39*v.u*v.u;"
    "v.z=(.51+.48*v.particle_random_3)*v.e*Math.sin(v.a);"
    "v.turn=v.a+347*v.u;"
    "v.frame=v.u<.18?0:v.u<.62?1+Math.mod(Math.floor(11*v.u),4):v.u<.81?4:v.u<.93?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.57+.45*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:peen_shed",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/peen_shed"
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
                "max_lifetime": 1.18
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
                    "texture_height": 42,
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
