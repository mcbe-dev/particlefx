"""검댕 흡착 · 검은 덩이가 눈앞에서 움푹 패이며 피격 흔적을 삼키고 검댕이 아래로 떨어집니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.72, 'body': True, 'floor': 0, 'every': 1.81}
SECONDS = 3.62
COLORS = {'k': '131021', 'a': '251d31', 'b': '3a3446', 'c': '55515d', 'd': '8f8990', 'e': 'e5c687', 'f': 'fff8c9'}
TILES = [
    (2, 3, """
...cc.
.ccdde
bbecbc
.kabb.
"""),
    (1, 2, """
..cccb.
.cbdcaa
cbekeba
cbekaba
.bkkka.
"""),
    (1, 2, """
...ccc..
.cbaaaba
cbkkkkba
bakkkkba
.akkkba.
..bbaa..
"""),
    (1, 3, """
..b..a.
.bak.ba
ba..baa
.ka.aa.
"""),
    (3, 3, """
.b.a
..a.
.k..
"""),
    (4, 4, """
.a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.67-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.055+.053*v.j);"
    "v.d=0.86;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.ca*(.31-.13*v.s);"
    "v.y=1.11+.24*v.sa-.84*v.u*v.u*v.u;"
    "v.z=.92+.36*v.s+.17*v.ca;"
    "v.turn=v.a+79*v.u;"
    "v.frame=(v.u<0.17?0:(v.u<0.33?1:(v.u<0.61?2:(v.u<0.78?3:(v.u<0.91?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pitch_catch",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pitch_catch"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.67-v.emitter_age"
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
                    "texture_height": 60,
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
