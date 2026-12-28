"""세이렌의 유혹 · 귓가에 걸린 반짝이는 음표가 몸을 끌어당기듯 앞을 향해 차례로 빠져나갑니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['icon', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.31}
SECONDS = 4.62
COLORS = {'k': '291831', 'a': '482650', 'b': '70408c', 'c': 'a85fd3', 'd': 'e985ed', 'e': 'fbc5ff', 'f': 'fffff4'}
TILES = [
    (1, 1, """
..ed.
..edc
..dbb
.dc..
edb..
"""),
    (1, 1, """
...ee.
...edc
...dbb
.edd..
eddc..
.cb...
"""),
    (1, 2, """
..ed.
.dc..
db..a
b...a
"""),
    (1, 3, """
..d..b
c..a.
"""),
    (2, 3, """
d..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.17-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.13+.138*v.j);"
    "v.d=1.09;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.39+.19*v.s)+.23*Math.sin(513*v.u);"
    "v.y=1.59+.19*Math.sin(463*v.u+31*v.j)-.49*v.e;"
    "v.z=.23+1.16*v.e;"
    "v.turn=v.hand*(13-21*v.s);"
    "v.frame=(v.u<0.13?0:(v.u<0.39?1:(v.u<0.61?2:(v.u<0.81?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:siren_lure",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/siren_lure"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.17-v.emitter_age"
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
                    "texture_height": 40,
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
