"""수풀 은신 · 발치에서 고사리가 펼쳐져 하체를 가렸다가 잎이 양옆으로 갈라지며 흩어집니다."""
from pixels import sprite, strip

TAGS = ['structure', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.33}
SECONDS = 4.66
COLORS = {'k': '172f26', 'a': '20472c', 'b': '376237', 'c': '54823d', 'd': '77aa40', 'e': 'adce5a', 'f': 'e3ed8f'}
TILES = [
    (5, 6, """
..e..
..d.c
.bcb.
..a..
"""),
    (5, 5, """
..d...
..dcee
ecbdb.
.ccb..
..b...
..a...
"""),
    (3, 1, """
......ee.
.....edd.
..d..ccb.
..cd.cb..
...cdd.ee
.ee.bcdcb
.cddbcba.
..abca...
c..bc.edd
bdcbbcba.
..aba....
...b.....
...a.....
"""),
    (3, 1, """
.....ee..
....edc..
..d.dc..e
..ccdcddb
...cdcba.
.eedb...d
.bccb.ddb
..abcccba
ce.bcb...
bdcbb...c
..aba.ccb
...b.ba..
...a.....
"""),
    (3, 4, """
..e......
.edc...e.
.cb...dc.
.....bb..
.........
..cd.....
...b.....
"""),
    (5, 6, """
.e....
....d.
....b.
.c....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.birth=2.19-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,12);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.053*v.j);"
    "v.d=1.92-.053*v.j;"
    "v.rise=Math.min(1,v.time/.27);"
    "v.fly=Math.max(0,(v.t-1.51)/.5);"
    "v.x=(.52+.28*v.fly)*Math.cos(v.a);"
    "v.y=(.31+.08*v.q)*v.rise+.17*v.fly;"
    "v.z=.44*Math.sin(v.a)+.17*v.fly*Math.cos(v.a);"
    "v.turn=v.hand*(5+11*v.q+51*v.fly);"
    "v.frame=v.rise<.38?0:(v.rise<.79?1:(v.t<1.51?(2+Math.mod(Math.floor(5*v.t+v.q),2)):(v.t<1.85?4:5)));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.87+.18*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:brush_hide",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/brush_hide"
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
                "max_lifetime": "2.19-v.emitter_age"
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
                    "0.5*v.size",
                    "0.5*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 16,
                    "texture_height": 96,
                    "uv": [
                        "v.flip<0?16:0",
                        "16*v.frame"
                    ],
                    "uv_size": [
                        "16*v.flip",
                        16
                    ]
                }
            }
        }
    }
}
