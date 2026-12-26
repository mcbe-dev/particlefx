"""해주 · 발목에서 어깨까지 보랏빛 저주 조각이 하얗게 깨지며 몸에서 떨어집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.09}
SECONDS = 4.18
COLORS = {'k': '241937', 'a': '4d2768', 'b': '9353ad', 'c': 'd58af1', 'd': '51c8ae', 'e': '9bf7ce', 'f': 'f1fff4'}
TILES = [
    (3, 3, """
.b
ba
"""),
    (2, 1, """
..b.
.ca.
bak.
.ak
..k
"""),
    (2, 1, """
..c.
.fba
edak
.da.
..d
"""),
    (2, 1, """
..f.
.ffe
ffef
.fe.
..f
"""),
    (1, 1, """
e...f
.f...
....
...fe
..d
"""),
    (1, 1, """
f.....
....e
....
......
..d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.95-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,17);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.057*v.j);"
    "v.d=.66+.14*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.jump=Math.pow(Math.max(0,(v.u-.43)/.57),2);"
    "v.x=(.49+.36*v.jump)*Math.cos(v.a);"
    "v.y=(.19+.066*v.j)+.16*v.jump+.06*v.s;"
    "v.z=(.27+.33*v.jump)*Math.sin(v.a);"
    "v.turn=v.hand*(12+59*v.jump);"
    "v.frame=v.u<.11?0:(v.u<.39?1:(v.u<.51?2:(v.u<.67?3:(v.u<.83?4:5))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hex_shed",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hex_shed"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.923
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 54
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.95-v.emitter_age"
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
