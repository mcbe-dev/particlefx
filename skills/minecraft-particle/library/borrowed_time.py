"""시한 모래 · 머리 위 모래시계가 비워지고 마지막 모래알이 떨어지면 황금 테두리가 부서집니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.35}
SECONDS = 4.7
COLORS = {'k': '26182b', 'a': '5b342c', 'b': '985933', 'c': '83b5c2', 'd': 'e79437', 'e': 'ffd268', 'f': 'fff6cc'}
TILES = [
    (3, 7, """
..eeeeee..
..bccccb..
"""),
    (2, 1, """
.deeeeeeeed.
.abbbbbbbba.
..dcc....d..
..beffeeec..
...cffeeb...
....cfed....
.....db.....
....b..c....
...b....c...
..c......b..
..d......c..
.deeccccced.
.abbbbbbbba.
"""),
    (2, 1, """
.deeeeeeeed.
.abbbbbbbba.
..dcc....d..
..beff...c..
...cffeeb...
....cfed....
.....fb.....
....bf.c....
...b....c...
..c......b..
..d.dded.c..
.deeccccced.
.abbbbbbbba.
"""),
    (2, 1, """
.deeeeeeeed.
.abbbbbbbba.
..dcc....d..
..b......c..
...cffeeb...
....cfed....
.....fb.....
....b..c....
...b..f.c...
..c......b..
..deddeddc..
.deeccccced.
.abbbbbbbba.
"""),
    (2, 1, """
.deeeeeeeed.
.abbbbbbbba.
..dcc....d..
..b......c..
...cf...b...
....cfed....
.....fb.....
....bf.c....
...b....c...
..c.dded.b..
..deddeddc..
.deeccccced.
.abbbbbbbba.
"""),
    (2, 1, """
.deeeeeeeed.
.abbbbbbbba.
..dcc....d..
..b......c..
...c....b...
....c..d....
.....db.....
....b..c....
...b.de.c...
..c.dded.b..
..deddeddc..
.deeccccced.
.abbbbbbbba.
"""),
    (3, 7, """
..d....e..
..b..d.b..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=2.05;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=0;"
    "v.y=2.2+.044*v.s;"
    "v.z=0;"
    "v.turn=0;"
    "v.frame=v.u<.035?0:(v.u<.2?1:(v.u<.4?2:(v.u<.6?3:(v.u<.8?4:(v.u<.954?5:6)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.78):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:borrowed_time",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/borrowed_time"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 2.21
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
                    "texture_height": 112,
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
