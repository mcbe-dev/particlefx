"""도화선 올가미 · 앞쪽 바닥에서 불붙은 심지가 양쪽으로 타들어 가다 발목 높이에서 한꺼번에 튑니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 4.65, 'height': 3.85, 'focus_z': 1.2, 'body': True, 'floor': 0, 'every': 1.84}
SECONDS = 3.68
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '947762', 'x': 'c59b6c'}
TILES = [
    (1, 2, """
..f..
.ede.
edcgg
.bcgx
"""),
    (1, 1, """
..ef..
.fed..
.decg.
.bcgxx
.ab...
"""),
    (1, 1, """
...f..
.f.ed.
.eddc.
.ccba.
.a...b
"""),
    (1, 2, """
..e..
.edc.
.cba.
a..b.
"""),
    (2, 2, """
.d..
..b.
a..
"""),
    (3, 3, """
.a
.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.7-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.time=v.t-(.12+.117*v.i);"
    "v.d=.61-.021*v.i;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.64*Math.sin(23*v.i)+.28*v.e);"
    "v.y=(.13+.056*v.i)*v.s+.13;"
    "v.z=.89+.21*v.i+.06*v.ca*v.u;"
    "v.turn=v.hand*(26-60*v.e);"
    "v.frame=(v.u<0.14?0:(v.u<0.26?1:(v.u<0.49?2:(v.u<0.74?3:(v.u<0.86?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wick_snare",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wick_snare"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.7-v.emitter_age"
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
                    "texture_height": 48,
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
