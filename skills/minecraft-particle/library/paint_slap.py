"""먹물 내리치기 · 굵은 먹물 자국이 왼쪽 위에서 바닥을 향해 비스듬히 그어지고 아래쪽 먹방울이 길게 흘러내립니다."""
from pixels import sprite, strip

TAGS = ['trail', 'drift']
PREVIEW = {'width': 4.2, 'height': 3.85, 'focus_z': 0.98, 'body': True, 'floor': 0, 'every': 1.92}
SECONDS = 3.84
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff'}
TILES = [
    (2, 3, """
.cd..
.dccb
.cba.
"""),
    (1, 2, """
..cbcc.
.dccbbb
caakbba
bakkkaa
.akkka.
"""),
    (2, 2, """
.cbba.
cakkkb
.akka.
.aka..
.kb...
"""),
    (2, 2, """
.baa.
.akb.
.ka..
.ak..
..a..
"""),
    (3, 3, """
.b.
.ka
.a.
"""),
    (4, 4, """
k
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.78-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.057*v.j);"
    "v.d=0.92;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=-.71+.18*v.j+.14*v.sa;"
    "v.y=1.64-.129*v.j-.46*v.u*v.u;"
    "v.z=1.96-.14*v.ca*v.e;"
    "v.turn=v.sa*17;"
    "v.frame=(v.u<0.1?0:(v.u<0.27?1:(v.u<0.56?2:(v.u<0.73?3:(v.u<0.87?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.05+.41*v.q):0;"
    "v.x=v.x*.55;"
    "v.y=1.68+(v.y-1.68)*.76;"
    "v.z=v.z*.55;"
    "v.size=v.size*.55;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:paint_slap",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/paint_slap"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.78-v.emitter_age"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            }
        }
    }
}
