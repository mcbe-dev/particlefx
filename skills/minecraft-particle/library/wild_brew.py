"""들뜬 마력 · 서로 다른 색의 불빛이 어깨와 무릎 사이를 번갈아 뛰어다니다 양쪽 귀 끝에서 작은 불꽃으로 샙니다."""
from pixels import sprite, strip

TAGS = ['glow', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.03}
SECONDS = 4.06
COLORS = {'c': '23ba7d', 'd': '68ed99', 'e': 'd7ffaf', 'f': 'fffff6', 'g': 'ee6986', 'x': 'ffa6ae', 'y': 'ffca49'}
TILES = [
    (2, 2, """
ec
dc
"""),
    (1, 1, """
.e.
efe
.c.
"""),
    (1, 2, """
e..d
"""),
    (2, 2, """
c
"""),
    (2, 2, """
xg
gg
"""),
    (1, 1, """
.x.
xfx
.g.
"""),
    (1, 2, """
x..g
"""),
    (2, 2, """
g
"""),
    (1, 1, """
.y.
yfy
.y.
"""),
    (2, 2, """
y
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.89-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.12+.144*v.j);"
    "v.d=v.j<6?.391:.52;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(v.j<6?(v.i==1?.46:.27):.287)+v.hand*.107*v.s;"
    "v.y=(v.j<6?.51+.69*Math.mod(v.i,2):1.5)+.26*v.u;"
    "v.z=0.17;"
    "v.turn=v.hand*(40+125*v.u);"
    "v.frame=v.j<6?(v.hand==1?0:4)+Math.min(3,Math.floor(v.u*4)):v.u<.52?8:9;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<6?.91:1.23):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wild_brew",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wild_brew"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 60,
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
