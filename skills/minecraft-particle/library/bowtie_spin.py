"""무한 궤적 · 서로 다른 두 색의 빛이 발밑에 누운 팔자 모양을 그려 따라가다 정면의 교차점에서 한꺼번에 꺼집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.206}
SECONDS = 4.412
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'g': 'f56e9b', 'x': 'd03561'}
TILES = [
    (1, 2, """
.ded.
deedc
.ccb.
"""),
    (1, 2, """
.ggg.
geggx
.xxx.
"""),
    (1, 3, """
eedcbb
"""),
    (1, 3, """
ggggxx
"""),
    (2, 3, """
d..b
"""),
    (2, 3, """
g..x
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.066-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.116+.142*v.i);"
    "v.d=0.896;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=41*v.i+114*v.u;"
    "v.x=v.hand*1.121*Math.sin(v.b);"
    "v.y=.021+.003*Math.mod(v.j,2);"
    "v.z=.473*Math.sin(2*v.b);"
    "v.turn=v.hand*63*Math.cos(v.b)-(v.yaw??0);"
    "v.frame=v.u<.21?Math.mod(v.j,2):v.u<.68?2+Math.mod(v.j,2):4+Math.mod(v.j,2);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.077):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bowtie_spin",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bowtie_spin"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.066-v.emitter_age"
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
                    "texture_height": 48,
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
            }
        }
    }
}
