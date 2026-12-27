"""응원 연기 · 양손에서 선명한 연기 두 줄이 구름처럼 퍼지고 어깨 너머에서 서로 다른 빛깔로 물듭니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.49}
SECONDS = 4.98
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'g': 'fe6474', 'x': 'cf3b45', 'y': '962d46'}
TILES = [
    (4, 4, """
dc
cb
"""),
    (2, 3, """
.eed.
edcdb
dccb.
"""),
    (2, 3, """
.edd..
dedcd.
cdcedc
.ccbb.
"""),
    (2, 3, """
..gxx.
.gxxgg
gxgxgx
.xxxy.
"""),
    (1, 2, """
..eddd.
.edcccd
eddddcc
dcdccbb
.bbbc..
"""),
    (1, 2, """
..ggxx.
.ggxxxg
gggggxx
gxgxxyy
.yyyx..
"""),
    (2, 4, """
d..c.
..b.c
"""),
    (2, 4, """
g..x.
..y.g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.35-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.126+.154*v.i);"
    "v.d=1.261;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.44+.426*v.u+.143*Math.sin(510*v.u+v.a));"
    "v.y=1.063+1.217*v.u;"
    "v.z=.22-.426*v.e;"
    "v.turn=v.a+73*v.u;"
    "v.frame=v.u<.11?0:v.u<.24?1:v.u<.43?2+Math.mod(v.j,2):v.u<.74?4+Math.mod(v.j,2):6+Math.mod(v.j,2);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.76+.67*v.e):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:fan_flare",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/fan_flare"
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
                "max_lifetime": "2.35-v.emitter_age"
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
                    "texture_height": 80,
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
