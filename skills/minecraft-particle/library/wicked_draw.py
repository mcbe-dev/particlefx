"""악의 갈취 · 앞쪽 적에게서 떨어져 나온 검붉은 핏방울이 양옆으로 휘어져 가슴 앞으로 뭉칩니다."""
from pixels import sprite, strip

TAGS = ['trail', 'magic']
PREVIEW = {'width': 5.53, 'height': 3.85, 'focus_z': 1.62, 'body': True, 'floor': 0, 'every': 1.71}
SECONDS = 3.42
COLORS = {'k': '351b36', 'a': '7c193a', 'b': 'c52a4a', 'c': 'fa4857', 'd': 'ff936c', 'e': 'ffd79b', 'f': 'fffbed'}
TILES = [
    (1, 2, """
..ed.
.dccb
.bbba
..aa.
"""),
    (1, 1, """
...d.
..ecb
.dcca
bba..
a....
"""),
    (1, 2, """
...d.
..edb
.bca.
aa...
"""),
    (1, 2, """
..dd.
.eecc
.dcb.
..a..
"""),
    (2, 2, """
.e.
efe
.d.
"""),
    (3, 3, """
e
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.57-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.061*v.j);"
    "v.d=.66+.11*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.x=v.hand*(.17*v.l+(.51+.2*v.q)*v.s);"
    "v.y=1.14+.34*v.ca*v.s-.17*v.sa*v.l;"
    "v.z=.48+2.71*v.l;"
    "v.turn=v.hand*(49-102*v.u);"
    "v.frame=(v.u<0.08?0:(v.u<0.23?1:(v.u<0.65?2:(v.u<0.8?3:(v.u<0.93?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.73+.35*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wicked_draw",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wicked_draw"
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
                "max_lifetime": "1.57-v.emitter_age"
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
