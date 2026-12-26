"""수줍은 홍조 · 대화 상대의 두 볼에 분홍색 빗금이 번지고 양옆으로 작은 하트가 하나씩 올라옵니다."""
from pixels import sprite, strip

TAGS = ['icon', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.82}
SECONDS = 3.64
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9'}
TILES = [
    (2, 3, """
c.c
.b.
"""),
    (1, 2, """
.d.d.
c.c..
.b...
"""),
    (1, 2, """
.d.d.d
c.c.c.
b.b.b.
"""),
    (1, 3, """
c..c.
.b...
"""),
    (1, 2, """
..d..
.cdc.
..b..
"""),
    (1, 1, """
dc.dc
edccc
cddcb
.cbb.
..a..
"""),
    (2, 3, """
d..c
.b..
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.68-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.12+.42*v.i);"
    "v.d=v.i==0?1.23:.81;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(v.i==0?.174:.33+.11*v.e);"
    "v.y=v.i==0?1.513:1.65+.47*v.e;"
    "v.z=v.i==0?.252:.15;"
    "v.turn=0;"
    "v.frame=v.i==0?(v.u<.21?0:v.u<.38?1:v.u<.78?2:v.u<.94?3:7):(v.u<.19?4:v.u<.71?5:v.u<.9?6:7);"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.i==0?.53:.76):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:shy_flush",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/shy_flush"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.68-v.emitter_age"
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
                    "texture_height": 64,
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
