"""약초 빻기 · 절구 한가운데서 첫 타격에 찢긴 잎이 튀고 두 번째 타격에는 고운 연두 분말이 풀풀 날립니다."""
from pixels import sprite, strip

TAGS = ['burst', 'cloud']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.68, 'every': 1.68}
SECONDS = 3.36
COLORS = {'a': '335630', 'b': '628b30', 'c': '9cbd3c', 'd': 'c9e64b', 'e': 'feffc1'}
TILES = [
    (1, 2, """
..ed.
.dec.
dcab.
.aa..
"""),
    (2, 2, """
.ddc
ccb.
.aa.
"""),
    (3, 3, """
db
ba
"""),
    (3, 3, """
a
"""),
    (2, 2, """
.de.
edc
.cc
"""),
    (1, 2, """
.ed.c
d..d.
.cb.b
"""),
    (2, 3, """
d..c
.c..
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
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<7?.045*v.q:.37+.099*v.q);"
    "v.d=v.j<7?.5:.67+.16*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.r=v.j<7?.44*v.e:.56*v.e;"
    "v.b=v.j<7?.41*v.s:.17*v.s+.57*v.u;"
    "v.x=v.r*Math.cos(v.a);"
    "v.y=v.b+.14*v.q*v.s;"
    "v.z=v.r*Math.sin(v.a);"
    "v.turn=v.a+(v.j<7?267*v.u:34*v.u);"
    "v.frame=v.j<7?Math.min(3,Math.floor(4*v.u)):4+Math.min(3,Math.floor(4*v.u));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:herb_pound",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/herb_pound"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 16
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.54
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
                    "texture_height": 64,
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
