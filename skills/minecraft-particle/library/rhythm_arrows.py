"""방향 발판 · 발밑에 생긴 네 방향 화살표가 왼쪽과 아래쪽을 먼저 가리킨 뒤 박자에 맞춰 전부 바깥으로 밀려납니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.159}
SECONDS = 4.318
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'g': 'ec6a89', 'x': 'fda5a9'}
TILES = [
    (2, 3, """
..c..
.cdc.
ccccc
..b..
"""),
    (1, 1, """
...e...
..ded..
.deeed.
deeeeed
..cec..
..ccc..
..bbb..
"""),
    (1, 1, """
...x...
..xgx..
.xgggx.
ggggggg
..ggg..
..xgx..
..ggg..
"""),
    (2, 3, """
..d..
.d.d.
d...d
"""),
    (2, 4, """
d...d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.019-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0.211);"
    "v.d=1.61;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=.492+.497*Math.clamp((v.u-.67)*3,0,1);"
    "v.x=v.r*Math.cos(90*v.j);"
    "v.y=0.023;"
    "v.z=v.r*Math.sin(90*v.j);"
    "v.turn=90*v.j-90-(v.yaw??0);"
    "v.frame=v.t<.482+.217*v.j?0:v.t<.722+.217*v.j?2:v.u<.76?1:v.u<.92?3:4;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.147):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rhythm_arrows",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rhythm_arrows"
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
                "max_lifetime": "2.019-v.emitter_age"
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
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
