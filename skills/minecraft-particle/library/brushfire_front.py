"""번지는 들불 · 마른 풀 끝에 옮겨붙은 불이 한 줄로 번지고 까맣게 탄 밑동만 남습니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.06}
SECONDS = 6.12
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb', 'g': 'b99957', 'x': '8e6e41'}
TILES = [
    (1, 3, """
...g..
.g.x.g
.xgxgx
..xxx.
"""),
    (1, 3, """
...e..
.gdd.g
.xddgx
..xcc.
"""),
    (1, 2, """
.d...e
.c.ded
cfeedd
deeedb
.dbbc.
"""),
    (1, 1, """
...e..
..ed..
d.df.d
.decdb
cbbbaa
.bakak
"""),
    (1, 4, """
.a.k..
kk.ak.
.kkk..
"""),
    (2, 6, """
k..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.94-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,12);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.1+.115*v.j);"
    "v.d=1.12+.15*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=-1.31+.215*v.j;"
    "v.y=.014+0.1875*(.87+.43*v.r);"
    "v.z=.31*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=v.u<.12?0:(v.u<.24?1:(v.u<.69?2+Math.mod(Math.floor(v.u*17+v.q),2):(v.u<.89?4:5)));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.87+.43*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:brushfire_front",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/brushfire_front"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.673
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 39
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.94-v.emitter_age"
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
