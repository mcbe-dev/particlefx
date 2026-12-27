"""뜨거운 국물 한입 · 뜨거운 국물이 입을 타고 내려가자 양 볼에 주홍빛이 돌고 귓구멍에서 압력솥처럼 뾰족한 김이 솟습니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.955}
SECONDS = 3.91
COLORS = {'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'g': 'cde2ec', 'x': '8ca6b9'}
TILES = [
    (3, 4, """
cdcb
ccba
"""),
    (2, 3, """
.ccc.
cddcb
cbbb.
"""),
    (3, 4, """
d.g.
.xg.
"""),
    (2, 2, """
..g...
.gg..g
.xgggx
..xgx.
..xg..
"""),
    (1, 2, """
.g..g..
ggx.ggg
gxg.gxx
.xgxgx.
..xxg..
..xg...
"""),
    (1, 3, """
g....g.
.x..g.x
g...x..
..x..x.
"""),
    (3, 3, """
.d.
dcc
.c.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.815-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(v.j<2?.114:v.j==2?.159:.183+.163*v.i);"
    "v.d=v.j<2?1.31:v.j==2?.532:.813;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.j<2?v.hand*.168:v.j==2?0:v.hand*(.248+.364*v.e);"
    "v.y=v.j<2?1.486:v.j==2?1.414-.414*v.u:1.586+.537*v.u;"
    "v.z=v.j<3?.266:.056;"
    "v.turn=v.j<3?0:v.hand*26;"
    "v.frame=v.j<2?(v.u<.16?0:v.u<.71?1:0):v.j==2?6:v.u<.16?2:v.u<.37?3:v.u<.64?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<3?.726:.931):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:steam_ears",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/steam_ears"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.815-v.emitter_age"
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
