"""빈 바닥 울림 · 밟은 타일의 네 모서리에 먼지가 모입니다. 속이 빈 타일만 모서리가 한 번 더 들썩여 위치를 알립니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.18}
SECONDS = 4.36
COLORS = {'k': '22222f', 'a': '3c4055', 'b': '595d75', 'c': '7c8298', 'd': 'a4acc0', 'e': 'c8d2e1', 'f': 'f3f8fe'}
TILES = [
    (2, 3, """
abc.
aa..
"""),
    (1, 2, """
.cddc.
.ba..
.ca..
"""),
    (1, 2, """
.defed
.cb...
.ca...
.d....
"""),
    (1, 2, """
.c..a.
..b...
a.....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.06-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.11+.061*v.j);"
    "v.d=1.54;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.424*Math.cos(45+90*v.j);"
    "v.y=.019+.026*Math.abs(Math.sin(360*v.u));"
    "v.z=.424*Math.sin(45+90*v.j);"
    "v.turn=90-v.h+90*v.j;"
    "v.frame=(v.u<0.12?0:(v.u<0.28?1:(v.u<0.41?3:(v.u<0.64?2:(v.u<0.83?1:3)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.02):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hollow_tile",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hollow_tile"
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
                "max_lifetime": "2.06-v.emitter_age"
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
                    "texture_height": 32,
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
