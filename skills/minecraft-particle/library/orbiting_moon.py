"""달의 호위 · 작은 초승달이 어깨를 돌며 길고 푸른 꼬리를 남기고 머리 위로 올라가 둥근 보름달이 됩니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['orbit', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.29}
SECONDS = 4.58
COLORS = {'k': '152645', 'a': '283978', 'b': '3960b2', 'c': '448fea', 'd': '6adffd', 'e': 'c5fbff', 'f': 'ffffff'}
TILES = [
    (1, 2, """
...eed.
..ed...
.ed....
.ed....
..ed...
...eed.
"""),
    (1, 2, """
...eee.
..efe..
.eed...
.ddc...
..dcc..
...ddd.
"""),
    (1, 2, """
..eee..
.effed.
eedddcb
edddccb
.ddccb.
..ccb..
"""),
    (3, 4, """
.ed.
dc.
"""),
    (3, 4, """
e..b
"""),
    (4, 4, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.15-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.14+.119*v.j);"
    "v.d=0.94;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.theta=417*v.u;"
    "v.rise=Math.max(0,2*v.u-1);"
    "v.rad=1-v.rise;"
    "v.x=.79*Math.cos(v.theta)*v.rad;"
    "v.y=1.31+.19*Math.sin(v.theta)+.96*v.rise;"
    "v.z=.61*Math.sin(v.theta);"
    "v.turn=19*Math.sin(v.theta);"
    "v.frame=v.j==0?(v.u<.21?0:(v.u<.56?1:(v.u<.89?2:4))):(v.u<.44?3:(v.u<.76?4:5));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<1?1.33:.86):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:orbiting_moon",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/orbiting_moon"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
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
                }
            }
        }
    }
}
