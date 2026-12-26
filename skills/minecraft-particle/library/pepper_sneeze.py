"""후추 재채기 · 후추를 맡은 캐릭터의 얼굴 앞에서 작은 숨이 한 번 떨리고 하얀 재채기가 앞으로 터집니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 4.15, 'height': 3.85, 'focus_z': 0.96, 'body': True, 'floor': 0, 'every': 1.43}
SECONDS = 2.86
COLORS = {'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'f': 'fffdf0', 'g': '583124', 'x': '9a5534'}
TILES = [
    (2, 3, """
de.
eca
"""),
    (2, 2, """
.ef.
ddeb
.cb.
"""),
    (1, 2, """
.eedd.
e..edc
d...bc
.ccba.
"""),
    (1, 2, """
.ee..
d...c
..bc.
"""),
    (1, 3, """
e...d
"""),
    (3, 3, """
g.
.x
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
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<3?.02:.39+.12*v.q);"
    "v.d=v.j<3?.28:.56;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.38*v.u*Math.cos(v.a);"
    "v.y=1.53-.49*v.u+.22*v.u*Math.sin(v.a);"
    "v.z=.44+(v.j<3?.08*v.s:(.72+.81*v.q)*v.e);"
    "v.turn=v.a+64*v.u;"
    "v.frame=v.j>6?5+Math.min(1,Math.floor(2*v.u)):Math.min(4,Math.floor(5*v.u));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pepper_sneeze",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pepper_sneeze"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.29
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
