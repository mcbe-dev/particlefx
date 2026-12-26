"""빛 가두기 · 손에 든 빈 병 앞으로 떠다니던 불빛이 좁은 병목을 지날 때 길게 늘어나고 바닥에서 한 방울씩 빛나는 액체로 뭉칩니다."""
from pixels import sprite, strip

TAGS = ['glow', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.34}
SECONDS = 4.68
COLORS = {'a': '15514c', 'b': '1e8466', 'c': '23ba7d', 'd': '68ed99', 'e': 'd7ffaf'}
TILES = [
    (1, 1, """
.d.
ded
.c.
"""),
    (2, 2, """
e
d
"""),
    (2, 1, """
e
d
c
b
"""),
    (2, 1, """
d
c
b
"""),
    (1, 2, """
eed
dcb
"""),
    (1, 2, """
eccd
bbaa
"""),
    (1, 2, """
b..d
"""),
    (2, 2, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=2.2-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.098+.169*v.j);"
    "v.d=1.23;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=Math.max(0,1-v.u/.46);"
    "v.b=Math.clamp((v.u-.44)*5,0,1);"
    "v.x=.34+.53*v.r*Math.cos(v.a)+.038*(v.j-2)*v.b;"
    "v.y=1.35+.41*v.r-.35*v.b+.027*v.j*v.b;"
    "v.z=.46+.52*v.r*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.21?0:(v.u<0.37?1:(v.u<0.49?2:(v.u<0.61?3:(v.u<0.71?4:(v.u<0.89?5:(v.u<0.96?6:7)))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.79):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bottle_capture",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bottle_capture"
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
                "max_lifetime": "2.2-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 48,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
