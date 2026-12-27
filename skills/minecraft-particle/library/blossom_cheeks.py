"""꽃 피는 칭찬 · 양쪽 뺨에 조그맣게 돋아난 꽃이 입가에서 귀 쪽으로 번갈아 피고 낱잎으로 풀립니다."""
from pixels import sprite, strip

TAGS = ['magic', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.053}
SECONDS = 4.106
COLORS = {'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'g': 'fbdc55', 'x': '83c56d'}
TILES = [
    (3, 3, """
xx
.x
"""),
    (2, 2, """
.dc
dcb
.x.
"""),
    (2, 2, """
.d.
dgd
.c.
"""),
    (1, 2, """
.ed..
ecgdc
.dcc.
..x..
"""),
    (1, 3, """
d...c
.c.b.
"""),
    (3, 3, """
cd
b.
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
    "v.birth=1.913-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.115+.165*v.j);"
    "v.d=1.063;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.r=Math.clamp((v.u-.72)*3.6,0,1);"
    "v.x=v.hand*(.159+.131*v.i+.249*v.r);"
    "v.y=1.489+.092*v.i+.031*v.s-.219*v.r*v.r;"
    "v.z=.263-.083*v.i;"
    "v.turn=v.hand*(34*v.s+110*v.r);"
    "v.frame=v.u<.16?0:v.u<.27?1:v.u<.44?2:v.u<.74?3:v.u<.84?4:v.u<.93?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.674):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:blossom_cheeks",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/blossom_cheeks"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.913-v.emitter_age"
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
