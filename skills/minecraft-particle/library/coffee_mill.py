"""원두 갈기 · 분쇄기 손잡이를 돌릴 때마다 갈색 원두가 깨지고 아래 틈에서 미세한 가루가 짧게 쏟아집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'burst']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.91, 'every': 1.99}
SECONDS = 3.98
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886'}
TILES = [
    (1, 1, """
.cc.
dbab
cbab
.aa.
"""),
    (1, 1, """
.cc.
da.b
b.aa
"""),
    (1, 2, """
b.a
.b.
"""),
    (2, 2, """
cb
b.
"""),
    (2, 2, """
b.
.a
"""),
    (2, 2, """
a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.85-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.09+.169*v.i+.156*Math.mod(v.j,2));"
    "v.d=v.hand==1?.42:.53;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand==1?.143*Math.cos(v.i*123)*(1-v.e):.14*v.u*Math.cos(v.a);"
    "v.y=v.hand==1?.18*(1-v.e):-.14-.55*v.u*v.u;"
    "v.z=.13*(1-v.e)*Math.sin(v.a);"
    "v.turn=v.a+207*v.u;"
    "v.frame=v.hand==1?(v.u<.29?0:v.u<.53?1:v.u<.71?2:5):v.u<.18?3:v.u<.66?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.hand==1?.85:.74):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:coffee_mill",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/coffee_mill"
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
                "max_lifetime": "1.85-v.emitter_age"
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
