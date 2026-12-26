"""점토 누르기 · 엄지로 누른 점토 한가운데가 움푹 들어가고 밀려난 찰흙이 손가락 옆으로 비쭉 올라옵니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.75, 'every': 1.32}
SECONDS = 2.64
COLORS = {'k': '30202a', 'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0'}
TILES = [
    (4, 4, """
cd
cb
"""),
    (2, 3, """
..ddc.
.dedcc
dcbbba
.ccba.
"""),
    (1, 2, """
..ddcc.
.edcbcb
debaaba
dcaakba
.cbaac.
..bcb..
"""),
    (1, 1, """
.ddeed..
edccbcba
dbcaaabb
cbaakkba
bbaakkba
.cbbaca.
..cbba..
"""),
    (1, 2, """
.de.d...
ecc..cba
bc...abb
ba...kba
..b..ba.
.caac...
"""),
    (1, 3, """
.c...b.
b...a..
...c..b
"""),
    (3, 4, """
b..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=0.98;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=0;"
    "v.y=0.023;"
    "v.z=0;"
    "v.turn=0-(v.yaw??0);"
    "v.frame=(v.u<0.09?0:(v.u<0.19?1:(v.u<0.32?2:(v.u<0.69?3:(v.u<0.85?4:(v.u<0.95?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.24):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:clay_thumb",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/clay_thumb"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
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
