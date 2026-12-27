"""유령 마차 · 희미한 혼불 두 줄이 수레바퀴 간격으로 빠르게 지나가며 남은 연기가 안쪽으로 휩니다."""
# Spawn at the exact surface impact coordinates.
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.29}
SECONDS = 4.58
COLORS = {'k': '223136', 'a': '1b5959', 'b': '168e79', 'c': '31d5a2', 'd': '95fba9', 'e': 'e7ffbd', 'f': 'fffff6', 'g': '464969', 'x': '72749e'}
TILES = [
    (1, 3, """
.efe.
edcba
"""),
    (1, 3, """
.edc.
dcbaa
"""),
    (1, 3, """
.xgc.
ggga.
"""),
    (1, 3, """
.x.g.
g..a
"""),
    (3, 3, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.15-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,17);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.13+.117*v.i);"
    "v.d=0.81;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.71-.48*v.u*v.u);"
    "v.y= .13+.21*v.s+.57*v.q*v.u;"
    "v.z=-1.32+.31*v.i+.39*v.e;"
    "v.turn=v.hand*(37+76*v.u);"
    "v.frame=(v.u<0.19?0:(v.u<0.37?1:(v.u<0.61?2:(v.u<0.81?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.13+.17*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dusk_chariot",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dusk_chariot"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.923
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 54
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.15-v.emitter_age"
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
