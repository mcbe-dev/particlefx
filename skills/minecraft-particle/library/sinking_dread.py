"""철렁한 심장 · 가슴에 붉은 심장이 한 번 크게 뛴 뒤 파랗게 질려 아랫배까지 뚝 떨어집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.688}
SECONDS = 3.376
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'g': '64b9e6', 'x': '4963a8'}
TILES = [
    (2, 3, """
.c.c.
dcccb
.bba.
..a..
"""),
    (1, 2, """
.dd.dd.
cedcccb
cbbbbba
.bbbba.
..aba..
...a...
"""),
    (2, 3, """
.g.g.
dgggx
.bbx.
..x..
"""),
    (2, 2, """
.g.g.
ggggx
.ggx.
..x..
..x..
"""),
    (3, 4, """
g..x
.b..
"""),
    (4, 4, """
x
"""),
    (4, 4, """
g
b
"""),
    (3, 4, """
g.x
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.548-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j==0?.081:.582);"
    "v.d=v.j==0?1.165:.48;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.r=Math.clamp((v.u-.37)*2.4,0,1);"
    "v.x=-.109+(v.j==0?0:v.hand*.189);"
    "v.y=v.j==0?1.127+.094*v.s-.561*v.r*v.r:1.201-.412*v.u;"
    "v.z=0.236;"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.16?0:v.u<.36?1:v.u<.51?2:v.u<.76?3:v.u<.89?4:5):v.u<.67?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.824):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sinking_dread",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sinking_dread"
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
                "max_lifetime": "1.548-v.emitter_age"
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
                    "texture_height": 80,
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
