"""험담 · 입 옆에서 새까만 낙서 같은 웃음 세 개가 빠르게 자라나며 비스듬히 위로 흩어집니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.672}
SECONDS = 3.344
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0'}
TILES = [
    (2, 3, """
b.b
aaa
"""),
    (1, 3, """
bb..b
.aba.
"""),
    (1, 1, """
b...b
.b.b.
.....
ab.ba
.aba.
..a..
"""),
    (1, 1, """
cc...c
.b..b.
......
b...ab
.b.aa.
..aa..
"""),
    (1, 1, """
d...b.
.b..a.
......
.a...b
..a.a.
"""),
    (1, 3, """
b...a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.532-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.072+.183*v.j);"
    "v.d=0.831;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.113+(.389+.189*v.j)*v.e;"
    "v.y=1.454+.143*v.s+.271*v.u*v.u-.161*v.j;"
    "v.z=0.313;"
    "v.turn=26*v.s+19*v.j;"
    "v.frame=(v.u<0.13?0:(v.u<0.27?1:(v.u<0.46?2:(v.u<0.71?3:(v.u<0.86?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.786+.112*v.j):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:loud_whisper",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/loud_whisper"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.532-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 48,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            }
        }
    }
}
