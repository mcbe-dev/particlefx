"""거미줄 눈가리개 · 양 관자놀이에서 얇은 거미줄이 겹치며 시야를 감싸고 아래부터 한 겹씩 끊어집니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.16}
SECONDS = 4.32
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff'}
TILES = [
    (3, 5, """
.eddc.
d..cba
"""),
    (1, 4, """
....eeedc.
.dddc..cbb
cb......aa
"""),
    (2, 5, """
.edc..d.
b..cba.a
"""),
    (3, 5, """
.c..a
b..a.
"""),
    (4, 5, """
d..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.02-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.13+.127*v.i);"
    "v.d=1.14;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.drop=Math.max(0,(v.u-.47)/.53);"
    "v.x=v.hand*(.38-.31*v.e+.39*v.drop);"
    "v.y=1.56+.047*v.i-.46*v.drop;"
    "v.z=.365+.13*v.drop;"
    "v.turn=v.hand*(21-13*v.i-31*v.drop);"
    "v.frame=(v.u<0.13?0:(v.u<0.46?1:(v.u<0.61?2:(v.u<0.84?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.91):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:silk_blindfold",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/silk_blindfold"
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
                "max_lifetime": "2.02-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
