"""회전 삼연사 · 세 갈래 바람이 화살을 따라 연달아 치솟고 전방 위에서 좁혀지며 바닥으로 내리꽂힙니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 6.42, 'height': 3.85, 'focus_z': 2.05, 'body': True, 'floor': 0, 'every': 2.03}
SECONDS = 4.06
COLORS = {'k': '152645', 'a': '283978', 'b': '3960b2', 'c': '448fea', 'd': '6adffd', 'e': 'c5fbff', 'f': 'ffffff'}
TILES = [
    (1, 3, """
.eedc.
dcba.
"""),
    (1, 3, """
..feee
edcba.
"""),
    (1, 3, """
.e..d
c..a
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
    "v.birth=1.89-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.12+.058*v.j);"
    "v.d=0.91;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.x=.24*v.l+(Math.mod(v.j,3)-1)*.86*v.s;"
    "v.y=1.17+1.21*v.s-.94*v.u*v.u;"
    "v.z=1.19+2.97*v.e;"
    "v.turn=81-164*v.u;"
    "v.frame=(v.u<0.19?0:(v.u<0.41?1:(v.u<0.69?2:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spiral_triplet",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/spiral_triplet"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.89-v.emitter_age"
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
                    "texture_height": 32,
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
