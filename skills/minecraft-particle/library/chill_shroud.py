"""한기 휘감기 · 앞쪽 발 밑에서 회색 서리가 피어오르고 날카로운 눈꽃이 되며 허리 높이를 감쌉니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'cloud']
PREVIEW = {'width': 4.86, 'height': 3.85, 'focus_z': 1.3, 'body': True, 'floor': 0, 'every': 2.36}
SECONDS = 4.72
COLORS = {'k': '152645', 'a': '283978', 'b': '3960b2', 'c': '448fea', 'd': '6adffd', 'e': 'c5fbff', 'f': 'ffffff'}
TILES = [
    (1, 2, """
..dd.
.cbba
ba...
"""),
    (1, 2, """
..dcc.
.eccbb
dccbbb
.baa..
"""),
    (1, 2, """
..e..
edec.
.ddec
.cbb.
"""),
    (1, 1, """
e..e..
.ee.e.
.dfd..
ed.dde
..e..d
"""),
    (1, 2, """
e..d.
...c.
.c...
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.22-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.063*v.j);"
    "v.d=1.17;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.theta=v.a+182*v.e;"
    "v.x=.63*Math.cos(v.theta);"
    "v.y=.16+1.09*v.e+.17*v.sa*v.u;"
    "v.z=2.19+.46*Math.sin(v.theta);"
    "v.turn=v.a+138*v.e;"
    "v.frame=(v.u<0.13?0:(v.u<0.39?1:(v.u<0.54?2:(v.u<0.83?3:(v.u<0.94?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.18-.31*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:chill_shroud",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/chill_shroud"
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
                "max_lifetime": "2.22-v.emitter_age"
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
