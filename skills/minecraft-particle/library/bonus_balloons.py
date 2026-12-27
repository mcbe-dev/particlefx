"""보너스 풍선 · 허리 양쪽에서 올라오는 풍선들이 어깨와 머리 높이에서 차례로 터지고 금색 종잇조각이 쏟아집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.41}
SECONDS = 4.82
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'f': 'fffbf4', 'g': '7ce8d4', 'x': '2ebfc9', 'y': '147493', 'z': 'ffd969'}
TILES = [
    (1, 2, """
..dc.
.ecba
.cba.
..a..
"""),
    (1, 1, """
.dcc.
deccb
dcccb
.bbb.
..a..
.b...
"""),
    (1, 1, """
.ggx.
geggx
gggxx
.xxy.
..y..
...y.
"""),
    (2, 2, """
.f.
efe
.e.
"""),
    (3, 3, """
zf
zz
"""),
    (3, 3, """
z
z
"""),
    (3, 3, """
z
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.27-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<2?.12:.883+.252*Math.mod(v.j,2));"
    "v.d=v.j<2?.79+.25*v.j:.74+.163*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.69+.077*Math.sin(v.t*343)+(v.j<2?0:.377*v.e*Math.cos(v.i*91)));"
    "v.y=v.j<2?.688+(1.03+.474*v.j)*v.u:1.72+.474*Math.mod(v.j,2)+.254*Math.sin(v.i*119)*v.s-.79*v.u*v.u;"
    "v.z=.05+.15*v.q;"
    "v.turn=v.j<2?12*Math.sin(v.u*450):408*v.u;"
    "v.frame=v.j<2?(v.u<.16?0:v.u<.9?1+v.j:3):v.u<.31?4:v.u<.76?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<2?1.22:.91):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bonus_balloons",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bonus_balloons"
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
                "max_lifetime": "2.27-v.emitter_age"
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
