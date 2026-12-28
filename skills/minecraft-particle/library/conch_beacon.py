"""소라고둥의 부름 · 손앞의 물방울이 소라처럼 안쪽부터 말려 나가며 멀리 퍼지는 소리의 방향을 드러냅니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'trail']
PREVIEW = {'width': 5.94, 'height': 3.85, 'focus_z': 1.82, 'body': True, 'floor': 0, 'every': 2.43}
SECONDS = 4.86
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (2, 3, """
.eee.
ddccb
.cba.
"""),
    (1, 3, """
...eed.
.eddcb.
dcba...
"""),
    (2, 3, """
..edc.
dc..ba
b....a
"""),
    (2, 4, """
d..e.
b...a
"""),
    (3, 4, """
d..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.29-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.13+.057*v.j);"
    "v.d=1.12;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.turn=37*v.j+113*v.u;"
    "v.rad=.11+.97*v.u;"
    "v.x=Math.cos(v.turn)*v.rad;"
    "v.y=1.41+Math.sin(v.turn)*v.rad;"
    "v.z=1.31+2.19*v.u;"
    "v.turn=v.turn-39;"
    "v.frame=(v.u<0.16?0:(v.u<0.33?1:(v.u<0.62?2:(v.u<0.81?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.01+.19*v.u):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:conch_beacon",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/conch_beacon"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.29-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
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
                }
            }
        }
    }
}
