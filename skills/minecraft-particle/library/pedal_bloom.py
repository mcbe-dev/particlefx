"""발바닥 꽃장단 · 한쪽 발이 닿을 때마다 노랑 꽃잎이 차례로 벌어져 발바닥 아래 꽃 한 송이가 완성되고 다음 발로 박자가 옮겨갑니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.548}
SECONDS = 5.096
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be'}
TILES = [
    (3, 3, """
dc
dc
"""),
    (2, 2, """
.ed.
decc
.cb.
"""),
    (1, 1, """
.edd.
edded
deedc
.dcb.
..b..
"""),
    (1, 2, """
.dd..
ddcdc
dcbbc
.bb..
"""),
    (2, 3, """
d..c
.c.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.408-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.105+.67*Math.mod(v.j,2)+.091*v.i);"
    "v.d=0.957;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=60*v.i;"
    "v.x=v.hand*(.331+.216*Math.sin(v.b));"
    "v.y=.024+.001*v.i;"
    "v.z=.216*Math.cos(v.b)+.14*v.hand;"
    "v.turn=0-v.b-(v.yaw??0);"
    "v.frame=(v.u<0.12?0:(v.u<0.28?1:(v.u<0.63?2:(v.u<0.82?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.832):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pedal_bloom",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pedal_bloom"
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
                "max_lifetime": "2.408-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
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
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
