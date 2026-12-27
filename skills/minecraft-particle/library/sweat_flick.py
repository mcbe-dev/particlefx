"""땀 훔치기 · 이마에 맺힌 땀이 손등을 따라 한꺼번에 오른쪽으로 밀리고 굵은 한 방울이 팔꿈치 아래까지 떨어집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.78}
SECONDS = 3.56
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8'}
TILES = [
    (2, 2, """
ed
dc
"""),
    (1, 1, """
.e.
edc
.cb
"""),
    (2, 2, """
dc
cb
"""),
    (2, 1, """
e
d
c
"""),
    (2, 2, """
d
b
"""),
    (2, 2, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.64-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.097*v.j);"
    "v.d=1.12-.072*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=Math.clamp((v.t-.46)*3.6,0,1);"
    "v.r=Math.clamp((v.t-.71)*1.98,0,1);"
    "v.x=(.108*v.j-.16)*(1-v.b)+.31*v.b+(.17+.24*v.q)*v.r;"
    "v.y=1.722-.084*v.u+.074*Math.sin(180*v.b)-(.39+.38*v.q)*v.r*v.r;"
    "v.z=.25+.08*v.b+.15*v.r*Math.sin(v.a);"
    "v.turn=v.hand*15*v.r;"
    "v.frame=v.u<.19?0:v.u<.44?1:v.u<.59?2:v.u<.73?3:v.u<.91?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.61+.29*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sweat_flick",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sweat_flick"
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
                "max_lifetime": "1.64-v.emitter_age"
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
                    "texture_height": 36,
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
