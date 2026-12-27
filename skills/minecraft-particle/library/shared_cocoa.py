"""따뜻한 코코아 · 양손 사이에 떠오른 하얀 김 두 줄이 서로 마주 보며 말려 올라가 빈 하트 하나를 그립니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.059}
SECONDS = 4.118
COLORS = {'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0', 'f': 'fffff8'}
TILES = [
    (4, 3, """
de
db
.b
"""),
    (2, 3, """
.edd.
dc..c
d...b
.db..
"""),
    (2, 2, """
.eed.
de..c
d...b
.c...
..c..
...b.
"""),
    (2, 1, """
.efee.
de...e
d....d
d.....
.c....
..c...
...d..
....dd
"""),
    (2, 2, """
.de.e.
d....c
......
.c....
...b..
"""),
    (2, 4, """
d...c
.b...
"""),
    (3, 4, """
c..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.919-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(0.111);"
    "v.d=1.624;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.159+.057*Math.cos(348*v.u)*Math.abs(2*v.u-1));"
    "v.y=.934+.498*v.e;"
    "v.z=0.419;"
    "v.turn=0;"
    "v.frame=(v.u<0.14?0:(v.u<0.24?1:(v.u<0.39?2:(v.u<0.67?3:(v.u<0.8?4:(v.u<0.91?5:6))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.874):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:shared_cocoa",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/shared_cocoa"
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
                "max_lifetime": "1.919-v.emitter_age"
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
                    "texture_height": 70,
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
