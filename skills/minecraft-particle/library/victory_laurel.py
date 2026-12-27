"""월계관 수여 · 두 갈래 월계수 잎이 귀 뒤부터 이마로 감기며 마지막 잎에만 금빛이 번쩍입니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.93}
SECONDS = 3.86
COLORS = {'a': '335630', 'b': '628b30', 'c': '9cbd3c', 'd': 'c9e64b', 'e': 'feffc1', 'g': 'f6bd36'}
TILES = [
    (3, 3, """
cb
dc
"""),
    (2, 2, """
.dc
dca
bb.
"""),
    (1, 2, """
.dec.
ddcb.
cb...
"""),
    (1, 2, """
.egg.
ggdb.
cb...
"""),
    (2, 3, """
ed.
.cb
"""),
    (2, 3, """
b.c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.79-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.119+.136*v.i);"
    "v.d=1.28-.098*v.i;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.306-.066*v.i+.143*(1-v.e)*(1-v.e));"
    "v.y=1.74+.043*v.i+.067*(1-v.e);"
    "v.z=-.159+.131*v.i;"
    "v.turn=v.hand*(42*v.u-13*v.i);"
    "v.frame=v.u<.11?0:v.u<.24?1:v.u<.72?(v.i==3?3:2):v.u<.88?4:5;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.83):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:victory_laurel",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/victory_laurel"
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
                "max_lifetime": "1.79-v.emitter_age"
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
