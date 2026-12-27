"""응원단 꽃술 · 자주색과 민트색 꽃술이 양손에서 차례로 솟아 펼쳐지고 박자에 맞춰 마구 흔들립니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.085}
SECONDS = 4.17
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'g': '259887', 'x': '61ebbf', 'y': 'dcfcae'}
TILES = [
    (2, 4, """
cdbcb
bbbab
"""),
    (1, 2, """
.d.cc..
.bec.c.
ccbbdb.
.bccc..
..aa...
"""),
    (1, 2, """
e..d.c.
.ccdd.b
dbcedb.
.cdccbc
bbdbb.d
.b.a.c.
"""),
    (1, 2, """
c.d.c.d
.cedcb.
cdbeecd
.ccbdc.
.dbbcdc
c.bab.b
"""),
    (1, 2, """
.g.x.g.
xgyxgxg
.gxxg..
.gggxgx
xgxxg..
..g.xg.
"""),
    (1, 2, """
x..y.g.
.gxgx.x
xgxyxg.
.xgxggx
ggxgx.x
.g.g.x.
"""),
    (2, 3, """
c..d..
.c..b.
b.b..c
"""),
    (2, 3, """
x..g.
..g.x
g..g.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.945-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.126+.131*v.j);"
    "v.d=1.422;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.472+.175*v.s+.073*Math.sin(1668*v.u));"
    "v.y=1.026+.828*v.s+.128*Math.sin(1260*v.u);"
    "v.z=0.228;"
    "v.turn=v.hand*31*Math.sin(1703*v.u);"
    "v.frame=v.u<.11?0:v.u<.23?1:v.u<.83?2+2*v.j+Math.mod(Math.floor(v.u*24),2):6+v.j;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.072):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cheering_poms",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cheering_poms"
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
                "max_lifetime": "1.945-v.emitter_age"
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
