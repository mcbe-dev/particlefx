"""빙글 도는 눈 · 두 눈이 빙글빙글 말려 들어가다 일제히 가로로 납작해집니다."""
from pixels import sprite, strip

TAGS = ['magic']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.67}
SECONDS = 3.34
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee'}
TILES = [
    (2, 3, """
bbba
"""),
    (1, 2, """
.cca.
a..a
.aa.
"""),
    (1, 1, """
.ccc.
b...b
b.bbb
b...a
.aaa.
"""),
    (1, 1, """
.ddd.
c...c
c.abc
c.a.c
.ba..
"""),
    (1, 1, """
.eed.
c.a.c
c.bc.
c...a
.bbb.
"""),
    (1, 3, """
.ddc.
baaab
"""),
    (2, 3, """
abba
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.53-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(0.116);"
    "v.d=1.15;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*.144;"
    "v.y=1.614+.026*Math.sin(1080*v.u)*v.s;"
    "v.z=0.257;"
    "v.turn=v.u<.76?v.hand*710*v.u:0;"
    "v.frame=v.u<.13?0:v.u<.26?1:v.u<.76?2+Math.mod(Math.floor(v.time*10),3):v.u<.87?5:6;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.59):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dazed_spirals",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dazed_spirals"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.53-v.emitter_age"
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
                    "texture_height": 56,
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
