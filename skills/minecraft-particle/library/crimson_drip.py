"""출혈 · 상처에서 떨어진 핏방울이 바닥에 닿는 순간 작게 튀고 잦아듭니다."""
from pixels import sprite, strip

TAGS = ['drift', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.02}
SECONDS = 4.04
COLORS = {'k': '380f26', 'a': '62112a', 'b': '99162a', 'c': 'ce2834', 'd': 'f14a43', 'e': 'ff8a61', 'f': 'ffc59b'}
TILES = [
    (4, 4, """
.d
cb
"""),
    (3, 2, """
..e
.dc
.eb
.ca
..a
"""),
    (3, 2, """
..d
..c
.ed
.fb
.da
.ba
"""),
    (1, 2, """
........
........
........
...d....
.ecbc...
..aba...
"""),
    (1, 3, """
d.....c.
.c...d..
....c...
..baab..
"""),
    (1, 3, """
d.......
.......c
........
..a.a...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.88-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.1+.22*v.j);"
    "v.d=.76;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.fall=Math.min(1,v.u/.69);"
    "v.x=v.hand*(.18+.24*v.q+.23*v.fall);"
    "v.y=(.68+.34*v.q)*(1-v.fall*v.fall)+.093;"
    "v.z=.22+.18*v.q+.23*v.fall;"
    "v.turn=0;"
    "v.frame=v.u<.16?0:(v.u<.41?1:(v.u<.69?2:(v.u<.78?3:(v.u<.9?4:5))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.84):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crimson_drip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/crimson_drip"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.273
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.88-v.emitter_age"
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
