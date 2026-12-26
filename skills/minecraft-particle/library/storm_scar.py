"""낙뢰 그을음 · 번개가 떨어진 자리에 흰 섬광이 번지고 갈라진 그을음만 남았다가 식습니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.38}
SECONDS = 4.76
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb'}
TILES = [
    (3, 4, """
..f..
.ffe.
efefe
.fed.
"""),
    (2, 3, """
f..d..f.
.eeeff..
..efffed
.fdeffe.
d.f..ef.
.....e..
"""),
    (1, 2, """
.d..c..c.
..cb..c..
...bbbc..
..bkkbccb
.caabb...
a..b..cb.
..c....c.
"""),
    (1, 2, """
.a.....a.
..ba..b..
...akkb..
..akkkabc
.baaka...
b..a..ab.
..a....a.
"""),
    (1, 4, """
...a....a
a...k....
..ba..b..
.a...a...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=2.17;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=0;"
    "v.y=0.023;"
    "v.z=0;"
    "v.turn=90-v.h;"
    "v.frame=(v.u<0.044?0:(v.u<0.13?1:(v.u<0.36?2:(v.u<0.81?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.68):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:storm_scar",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/storm_scar"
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
                "max_lifetime": 2.26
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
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
