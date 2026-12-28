"""진주 치유탄 · 진줏빛 탄환이 깨지며 옥빛 물방울이 맞은 곳을 떠받치고 중앙에 하얀 빛이 돋습니다."""
# Spawn at the exact hit point. PREVIEW.floor gives the display height only.
from pixels import sprite, strip

TAGS = ['glow', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.08, 'every': 2.19}
SECONDS = 4.38
COLORS = {'k': '223136', 'a': '1b5959', 'b': '168e79', 'c': '31d5a2', 'd': '95fba9', 'e': 'e7ffbd', 'f': 'fffff6', 'g': 'f7c1c5', 'x': 'f9eee4'}
TILES = [
    (1, 2, """
..xx.
.xffg
xxggg
.gga.
"""),
    (1, 2, """
..ee.
.edcc
dcbba
.cba.
"""),
    (1, 2, """
..ed.
.ec..
db..b
.baa.
"""),
    (1, 3, """
.d..e
c...a
"""),
    (2, 3, """
d..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.05-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,12);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.12+.056*v.j);"
    "v.d=0.96;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.rise=Math.clamp(2.39*v.u-1,0,1);"
    "v.x=v.sa*.71*v.s;"
    "v.y=-.41*v.s+.89*v.rise+.23*v.ca*v.s;"
    "v.z=.31*v.ca*v.s;"
    "v.turn=v.sa*61*v.s;"
    "v.frame=v.j<9?(v.u<.23?0:(v.u<.39?1:(v.u<.66?2:4))):(v.u<.47?0:3);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pearl_balm",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pearl_balm"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.673
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 39
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.05-v.emitter_age"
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
                    "texture_height": 40,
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
