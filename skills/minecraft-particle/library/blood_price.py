"""체력 전환 · 가슴의 붉은 빛이 둘로 찢어져 양팔을 따라 흐르며 손끝에서 푸른 마력으로 바뀝니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.81}
SECONDS = 3.62
COLORS = {'k': '351b36', 'a': '7c193a', 'b': 'c52a4a', 'c': 'fa4857', 'd': 'ff936c', 'e': 'ffd79b', 'f': 'fffbed', 'g': '2a65c9', 'x': '5dbbff', 'y': 'bcefff'}
TILES = [
    (1, 3, """
.eed.
dcbba
"""),
    (1, 3, """
.edc.
cbaa.
"""),
    (1, 3, """
.yxc.
xgca.
"""),
    (2, 3, """
.xxg
gga.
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
    "v.birth=1.67-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.time=v.t-(.13+.124*v.i);"
    "v.d=0.79;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.044+.39*v.e+.13*v.s);"
    "v.y=1.21-.44*v.u+.14*v.s;"
    "v.z=.29+.11*v.ca*v.s;"
    "v.turn=v.hand*(14+52*v.u);"
    "v.frame=(v.u<0.17?0:(v.u<0.41?1:(v.u<0.58?2:(v.u<0.77?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1+.16*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:blood_price",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/blood_price"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.67-v.emitter_age"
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
