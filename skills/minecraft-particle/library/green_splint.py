"""생채기 회복 · 다친 팔에서 작은 잎 두 쌍이 어긋나게 펴지고 잎맥을 따라 흰빛이 돌다 녹아듭니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['magic', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.87}
SECONDS = 3.74
COLORS = {'k': '202435', 'a': '41502b', 'b': '54873a', 'c': '8cbf40', 'd': 'dce860', 'e': 'fff1a8', 'f': 'fffff5'}
TILES = [
    (2, 3, """
.dc
bb.
"""),
    (1, 2, """
..ee.
.eddc
dcba.
ba...
"""),
    (1, 2, """
...ee.
.edcdb
deecba
cbaaa.
"""),
    (1, 2, """
..efe.
.efcdb
dfecba
cbaaa.
"""),
    (1, 3, """
.ed..
.c..a
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.73-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.14+.18*v.i);"
    "v.d=1.1;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.33+v.hand*(.09+.09*v.s);"
    "v.y=.93+.12*v.i+.19*v.u;"
    "v.z=.21+.076*v.s;"
    "v.turn=v.hand*(31-48*v.s);"
    "v.frame=(v.u<0.1?0:(v.u<0.22?1:(v.u<0.47?2:(v.u<0.74?3:(v.u<0.9?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.i==0?.78:.56):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:green_splint",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/green_splint"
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
                "max_lifetime": "1.73-v.emitter_age"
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
