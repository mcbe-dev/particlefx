"""입이 떡 · 입이 천천히 벌어지다가 깜짝 놀란 순간 아래턱이 뚝 떨어지고 두 줄의 흰 충격선이 딸려 나옵니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.641}
SECONDS = 3.282
COLORS = {'k': '321b34', 'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'g': 'fcfaf0'}
TILES = [
    (1, 3, """
aabaa
"""),
    (1, 3, """
.aaa.
.bka.
"""),
    (1, 2, """
.agga.
abkka
.bba.
"""),
    (1, 2, """
.gggg.
akkkka
akkbba
.bccb.
"""),
    (1, 1, """
.gggg.
akkkka
akkkka
abbbba
.bcca.
"""),
    (3, 3, """
gg
g.
"""),
    (3, 3, """
g.
.g
"""),
    (3, 3, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.501-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j==0?.074:.58);"
    "v.d=v.j==0?1.13:.498;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?0:v.hand*(.142+.107*v.e);"
    "v.y=v.j==0?1.481-.042*v.s:1.419-.236*v.u;"
    "v.z=0.262;"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.19?0:v.u<.36?1:v.u<.46?2:v.u<.54?3:v.u<.79?4:v.u<.91?2:0):v.u<.46?5:v.u<.83?6:7;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.695):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:jaw_drop",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/jaw_drop"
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
                "max_lifetime": "1.501-v.emitter_age"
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
                    "texture_height": 64,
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
