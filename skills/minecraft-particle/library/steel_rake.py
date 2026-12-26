"""철갈퀴 끌기 · 멀리 박힌 다섯 갈퀴 자국이 한꺼번에 발앞으로 끌려오며 바닥에 검붉은 금을 남깁니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 6.15, 'height': 3.85, 'focus_z': 1.92, 'body': True, 'floor': 0, 'every': 1.6}
SECONDS = 3.2
COLORS = {'k': '351b36', 'a': '7c193a', 'b': 'c52a4a', 'c': 'fa4857', 'd': 'ff936c', 'e': 'ffd79b', 'f': 'fffbed', 'g': 'd2dde7', 'x': '7988a0'}
TILES = [
    (5, 1, """
.....
.....
.....
.....
.....
.....
.....
.....
.....
.....
.xcgf
.xggf
.xgg.
..g..
"""),
    (5, 1, """
.....
.....
.....
.....
.....
.abca
..bca
..bd.
.abe.
.abde
.xcgf
.xggf
.xgg.
..g..
"""),
    (5, 1, """
..ba.
..ba.
.aba.
a.ba.
.abc.
.abca
..bca
..bd.
.abe.
.abde
.xcgf
.xggf
.xgg.
..g..
"""),
    (5, 1, """
.....
.....
.....
a.ba.
.abc.
.abca
..bca
..bd.
.abe.
.abde
.xcgf
.xggf
.xgg.
..g..
"""),
    (5, 1, """
.....
.....
.....
.....
.....
.....
.....
.....
.abe.
.abde
.xcgf
.xggf
.xgg.
..g..
"""),
    (5, 1, """
.....
.....
.....
.....
.....
.....
.....
.....
.....
.....
.....
.xggf
.xgg.
..g..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.birth=1.46-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.28);"
    "v.d=0.97;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=(v.j-2)*(.36-.14*v.u);"
    "v.y=.025+.005*v.j;"
    "v.z=3.65-2.34*v.u*v.u;"
    "v.turn=((v.j-2)*4)-(v.yaw??0);"
    "v.frame=(v.u<0.06?0:(v.u<0.13?1:(v.u<0.81?2:(v.u<0.91?3:(v.u<0.95?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:steel_rake",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/steel_rake"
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
                "max_lifetime": "1.46-v.emitter_age"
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
                    "0.5*v.size",
                    "0.5*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 16,
                    "texture_height": 96,
                    "uv": [
                        "v.flip<0?16:0",
                        "16*v.frame"
                    ],
                    "uv_size": [
                        "16*v.flip",
                        16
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
