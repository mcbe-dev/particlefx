"""연속 성공 · 첫 성공의 별이 오른쪽 어깨 위에서 튀고 다음 두 별이 머리 위를 차례로 건너며 마지막 별만 크게 빛납니다."""
from pixels import sprite, strip

TAGS = ['glow', 'icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.89}
SECONDS = 3.78
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3'}
TILES = [
    (3, 4, """
.ed.
.dc.
"""),
    (2, 2, """
..e..
.efe.
edfed
.cdc.
..b..
"""),
    (1, 1, """
...e...
...f...
..dfd..
efffffe
..dfd..
...e...
...d...
"""),
    (2, 2, """
..e..
.ede.
dcddb
.cdc.
..b..
"""),
    (3, 4, """
e..d
..c.
"""),
    (4, 4, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.75-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.085+.236*v.j);"
    "v.d=1.13-.11*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.49-.49*v.j;"
    "v.y=1.98+.21*v.s+.11*(1-Math.abs(1-v.j));"
    "v.z=.039*v.j;"
    "v.turn=v.j==2?0:18*(1-v.e);"
    "v.frame=v.u<.09?0:v.u<.32?1:v.u<.45?2:v.u<.75?3:v.u<.9?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.73+.21*v.j):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:star_relay",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/star_relay"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.75-v.emitter_age"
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
