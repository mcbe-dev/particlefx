"""암전 신호 · 바닥에서 밝게 빛나던 네 귀퉁이의 빛이 차례로 사라지고 마지막 조명만 발끝에 남아 작게 오므라듭니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.285}
SECONDS = 4.57
COLORS = {'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'f': 'fffdf0'}
TILES = [
    (1, 1, """
..ddd..
.deeed.
deeeeed
deeefed
deeeeed
.deeed.
..ddd..
"""),
    (2, 2, """
.dde.
deeed
eeeee
deeed
.ded.
"""),
    (2, 3, """
.cdc.
dedec
.ccc.
"""),
    (3, 4, """
.dc
dbb
"""),
    (3, 4, """
.ba
aa.
"""),
    (2, 4, """
b...a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.145-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(v.j<4?.219:.689);"
    "v.d=v.j<4?.641+.166*v.j:1.257;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.j<4?v.hand*.767:0;"
    "v.y=0.025;"
    "v.z=v.j<4?.596*(1-2*v.i):.139;"
    "v.turn=0-(v.yaw??0);"
    "v.frame=v.j<4?(v.u<.36?0:v.u<.63?1:v.u<.78?2:v.u<.91?3:5):v.u<.11?1:v.u<.51?0:v.u<.71?2:v.u<.87?3:4;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.508):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spot_out",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/spot_out"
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
                "max_lifetime": "2.145-v.emitter_age"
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
                    "texture_height": 60,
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
