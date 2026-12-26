"""염료 흡수 · 물감 통 위에 찍은 천 조각에서 남색 염료가 올을 따라 위로 번져 갑니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.84}
SECONDS = 3.68
COLORS = {'k': '142137', 'a': '2b4466', 'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'g': 'c79a72', 'x': 'e4cfaa', 'y': 'fff1cb'}
TILES = [
    (2, 1, """
yyyx
yyxx
yxgx
xggg
gggx
"""),
    (2, 1, """
yyxx
yxgx
xggg
ccgb
abba
"""),
    (2, 1, """
yyxx
yxgx
ccgc
bbca
aaak
"""),
    (2, 1, """
yycx
ccbb
bbca
aaab
akaa
"""),
    (2, 1, """
edcd
dcbc
bcba
abaa
akaa
"""),
    (2, 2, """
c.c.
.ba.
.a.k
"""),
    (3, 3, """
a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.7-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.08+.069*v.j);"
    "v.d=1.31-.061*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.19*(v.j-1.5);"
    "v.y=.18+.25*v.e;"
    "v.z=.022*v.j;"
    "v.turn=4*Math.sin(600*v.u+40*v.j);"
    "v.frame=Math.min(6,Math.floor(v.u*7));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.91):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dye_wick",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dye_wick"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.7-v.emitter_age"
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
