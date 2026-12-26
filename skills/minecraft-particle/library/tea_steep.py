"""찻잎 우리기 · 물 위에 떨어진 마른 찻잎이 천천히 펴지고 잎 가장자리에서 호박색이 물결을 따라 퍼집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'orbit']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.86, 'every': 2.25}
SECONDS = 4.5
COLORS = {'a': '335630', 'b': '628b30', 'c': '9cbd3c', 'd': 'c9e64b', 'g': '99532a', 'x': 'd89139', 'y': 'f6cc6a'}
TILES = [
    (4, 4, """
ba
aa
"""),
    (3, 4, """
dcb
ba.
"""),
    (3, 3, """
.dd.
dcbg
.bag
"""),
    (2, 2, """
..x..
.ddx.
yccbg
.bgx.
..g..
"""),
    (1, 2, """
..y.x..
.yd..x.
x.cbg.x
x..ga..
.x..gg.
"""),
    (1, 3, """
.y..x..
.....g.
.x....x
"""),
    (2, 4, """
y...g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.11-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.08+.098*v.j);"
    "v.d=1.64-.062*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.b=137*v.j+71*v.e;"
    "v.r=.089+.239*v.e;"
    "v.x=v.r*Math.cos(v.b);"
    "v.y=.02+.001*v.j;"
    "v.z=v.r*Math.sin(v.b);"
    "v.turn=v.b-(v.yaw??0);"
    "v.frame=(v.u<0.09?0:(v.u<0.24?1:(v.u<0.35?2:(v.u<0.54?3:(v.u<0.73?4:(v.u<0.89?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:tea_steep",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/tea_steep"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.273
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.11-v.emitter_age"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 70,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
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
