"""실 뽑기 · 방추 끝에서 솜뭉치가 길게 풀리고 한 올씩 가늘어져 바퀴 쪽으로 빨려 들어갑니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.42, 'every': 1.74}
SECONDS = 3.48
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9'}
TILES = [
    (1, 2, """
.eee
eedec
.dcab
"""),
    (2, 2, """
.ee.
eded
.dc.
..b.
"""),
    (2, 1, """
.ed.
edc.
.c..
..c.
..b.
"""),
    (2, 1, """
ed.
.c.
..c
..c
..b
..a
"""),
    (3, 1, """
e
c
c
b
a
"""),
    (3, 2, """
e
c
b
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.6-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.1+.13*v.j);"
    "v.d=0.68;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.16*Math.sin(v.a+320*v.u)*(1-v.u);"
    "v.y=.82*(1-v.u*v.u);"
    "v.z=.13*Math.cos(v.a+320*v.u)*(1-v.u);"
    "v.turn=15*Math.cos(v.a+320*v.u);"
    "v.frame=Math.min(6,Math.floor(v.u*7));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spindle_pull",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/spindle_pull"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.6-v.emitter_age"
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
