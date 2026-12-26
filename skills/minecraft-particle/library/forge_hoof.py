"""불말의 발굽 · 말발굽이 찍힌 자리에 편자 모양의 불씨가 달아올랐다가 검은 재로 식습니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.79}
SECONDS = 3.58
COLORS = {'k': '281d27', 'a': '513034', 'b': '97452a', 'c': 'e46622', 'd': 'f9ac2a', 'e': 'ffe782', 'f': 'fffbe9'}
TILES = [
    (3, 4, """
..aaa..
.bb.bb.
.b...b.
.......
a.....a
"""),
    (1, 3, """
...cdddc...
..cefffdc..
.deccbccec.
.cd.....dc.
.dc.....cd.
.ee.....de.
.ec.....ce.
.aa.....ab.
"""),
    (1, 2, """
...efffe...
..dfdcdfd..
.decbbbced.
.fdb...bdf.
.ed.....de.
.ef.....ef.
.db.....bd.
.ec.....ce.
.cc.....cc.
"""),
    (2, 3, """
...ddcd...
..cdbbdc..
.ccaaabcc.
.cba..abc.
.bb....db.
.bc....cb.
.ba....ab.
.ca....bc.
"""),
    (1, 3, """
...baaab...
..bakakab..
.aak...kaa.
.ak.....ka.
.ba.....aa.
.ak.....ka.
.ab.....ba.
"""),
    (2, 4, """
...b..a...
..a.....k.
.k.....a..
..k....k..
a........b
"""),
    (4, 6, """
.a..k.
......
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.54;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=0;"
    "v.y=0.019;"
    "v.z=0;"
    "v.turn=90-v.h;"
    "v.frame=(v.u<0.06?0:(v.u<0.16?1:(v.u<0.32?2:(v.u<0.53?3:(v.u<0.81?4:(v.u<0.92?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.87):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:forge_hoof",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/forge_hoof"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.67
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
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 98,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
