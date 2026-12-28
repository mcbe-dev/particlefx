"""조상령의 문지기 · 낮은 불씨를 따라 양쪽의 커다란 혼불이 일어서고 그 사이가 보랏빛으로 일렁입니다."""
# Spawn at the exact surface impact coordinates.
from pixels import sprite, strip

TAGS = ['magic', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.28}
SECONDS = 4.56
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff', 'g': '49c9bc', 'x': 'c4ffeb'}
TILES = [
    (1, 2, """
..g..
.xgg.
xxggg
.gcba
"""),
    (1, 1, """
...x..
..xg..
..xgg.
.xxggg
xxggga
.gcba.
"""),
    (1, 1, """
....x.
..xxg.
.xgg..
gg..g.
c..a..
"""),
    (1, 2, """
..eed.
.edcb.
dcbba.
b..a..
"""),
    (1, 3, """
.c..e
b..a.
"""),
    (2, 3, """
d..b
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
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.14+.118*v.i);"
    "v.d=1.06;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.first=Math.clamp(v.i/3,0,1);"
    "v.x=v.hand*(.27+.73*v.first+.13*Math.sin(379*v.u));"
    "v.y= .22+v.u*(.63+1.29*v.first);"
    "v.z=.21*v.sa;"
    "v.turn=v.hand*11*v.sa;"
    "v.frame=v.i<2?(v.u<.58?3:(v.u<.79?4:5)):(v.u<.23?0:(v.u<.49?1:(v.u<.63?2:(v.u<.81?4:5))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.08+.46*v.first):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ancestor_gate",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ancestor_gate"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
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
                    "texture_height": 48,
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
