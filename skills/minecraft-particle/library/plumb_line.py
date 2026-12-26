"""추락 예고 · 높은 곳에서 짧은 붉은 눈금이 아래로 모여들어 착탄 높이를 알린 뒤 땅에서 꺼집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 4.57, 'height': 3.85, 'focus_z': 1.16, 'body': True, 'floor': 0, 'every': 1.82}
SECONDS = 3.64
COLORS = {'k': '351b36', 'a': '7c193a', 'b': 'c52a4a', 'c': 'fa4857', 'd': 'ff936c', 'e': 'ffd79b', 'f': 'fffbed'}
TILES = [
    (2, 4, """
d...d
ba.ab
"""),
    (1, 3, """
.e...e.
cd...dc
ba...ab
"""),
    (1, 3, """
.edddde.
cba.abc
.aa.aa.
"""),
    (2, 4, """
.ecce.
.bbba.
"""),
    (4, 4, """
aa
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.68-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.j=Math.floor(v.id/2);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.09+.109*v.j);"
    "v.d=0.69;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=0;"
    "v.y=2.51-.175*v.j-(2.38-.175*v.j)*v.u*v.u;"
    "v.z=2.3;"
    "v.turn=0;"
    "v.frame=(v.u<0.12?0:(v.u<0.39?1:(v.u<0.72?2:(v.u<0.84?3:4))));"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.47-.09*v.j):0;"
    "v.axis=v.h-90+(0);"
    "v.pitch=11;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:plumb_line",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/plumb_line"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.71
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.68-v.emitter_age"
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
                "rotation": "v.turn*v.side"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 50,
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
                        "-v.side*Math.sin(v.axis)*Math.cos(v.pitch)",
                        "v.side*Math.sin(v.pitch)",
                        "v.side*Math.cos(v.axis)*Math.cos(v.pitch)"
                    ]
                }
            }
        }
    }
}
