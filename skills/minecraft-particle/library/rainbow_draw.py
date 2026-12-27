"""최고 희귀도 · 손바닥을 떠난 빛 한 점이 위로 튀어나오며 다섯 색의 꼬리를 부채처럼 펼쳤다가 정점에서 하얗게 터집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.96}
SECONDS = 3.92
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': 'f2646b', 'x': 'f7b848', 'y': '41cf86', 'z': '49b7dc', 'i': 'b881e8'}
TILES = [
    (3, 3, """
de
cb
"""),
    (2, 2, """
.f.
efe
.e.
"""),
    (3, 2, """
g
g
g
g
"""),
    (3, 2, """
x
x
x
x
"""),
    (3, 2, """
y
y
y
y
"""),
    (3, 2, """
z
z
z
z
"""),
    (3, 2, """
i
i
i
i
"""),
    (1, 1, """
..f..
.efe.
ffeff
.efe.
..f..
"""),
    (2, 3, """
e..d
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
    "v.birth=1.82-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(v.j==0?.081:v.j<6?.324:.94);"
    "v.d=v.j==0?1.14:v.j<6?.92:.61;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.b=90*Math.mod(v.j+2,4)+45;"
    "v.r=v.j<6?0:.49*v.e;"
    "v.x=.36+(v.j<6?(v.j==0?0:.294*(v.j-3)*v.s):v.r*Math.cos(v.b));"
    "v.y=v.j==0?1.046+1.146*Math.min(1,v.u/.76):v.j<6?1.24+.95*v.e:2.19+v.r*Math.sin(v.b);"
    "v.z=0.46;"
    "v.turn=v.j>0&&v.j<6?(v.j-3)*(24-48*v.u):0;"
    "v.frame=v.j==0?(v.u<.46?0:v.u<.74?1:v.u<.91?7:8):v.j<6?(v.u<.72?1+v.j:v.u<.94?8:9):v.u<.42?1:v.u<.79?8:9;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1.29:.97):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rainbow_draw",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rainbow_draw"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.82-v.emitter_age"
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
