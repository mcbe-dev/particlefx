"""승리의 월계 · 허리 양쪽에서 금빛 잎이 한 쌍씩 돋아 어깨를 감싼 뒤 위에서부터 바람에 날립니다."""
from pixels import sprite, strip

TAGS = ['glow', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.17}
SECONDS = 4.34
COLORS = {'k': '543023', 'a': '8e4e23', 'b': 'c37c27', 'c': 'e2a632', 'd': 'ffc946', 'e': 'ffee8c', 'f': 'ffffd6'}
TILES = [
    (4, 4, """
.d
eb
"""),
    (3, 3, """
..ed
.edb
dcb.
ba..
"""),
    (1, 1, """
.......e
...d..ed
...d.cec
..eddec.
..cdfb..
...efde.
.cdb..de
ab......
"""),
    (1, 1, """
.......f
...e..fe
...e.dfd
..feefd.
..defc..
...ffef.
.dec..ef
bc......
"""),
    (2, 2, """
...e..
..ed.c
.f..a.
d..b..
..a...
"""),
    (2, 3, """
.....e
.c....
....d.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.03-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.14+.119*v.i);"
    "v.d=1.69-.19*v.i;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.loose=Math.clamp((v.time-v.d+.39)/.39,0,1);"
    "v.x=v.hand*(.29+.52*Math.sin(137*v.i/5)+.25*v.loose);"
    "v.y=.46+.19*v.i+.39*v.loose+.05*v.s;"
    "v.z=.25+.11*Math.sin(180*v.i/5)+.31*v.loose;"
    "v.turn=v.hand*(5-17*v.i+119*v.loose);"
    "v.frame=v.time<.052?0:(v.time<.124?1:(v.loose>.75?5:(v.loose>.51?4:(Math.abs(v.t-.86-.063*v.i)<.086?3:2))));"
    "v.flip=-v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.8-.033*v.i):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:victor_laurel",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/victor_laurel"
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
                "max_lifetime": "2.03-v.emitter_age"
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
