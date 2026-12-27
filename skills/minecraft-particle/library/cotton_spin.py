"""솜사탕 감기 · 가느다란 분홍 실이 회전하는 끝점으로 휘어 들어가며 안쪽부터 둥실둥실한 솜으로 뭉칩니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'orbit']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.83, 'every': 2.64}
SECONDS = 5.28
COLORS = {'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'g': 'ffe1ee', 'x': 'fff6f4'}
TILES = [
    (2, 2, """
e..
.d.
..c
"""),
    (2, 2, """
eg.
.e.
.dc
"""),
    (2, 2, """
.gg.
eegd
.ddc
"""),
    (1, 2, """
..xgg.
.gxgge
ggeedd
.eedcc
"""),
    (1, 2, """
.eg..e
g..de.
.d..c.
"""),
    (2, 3, """
e..d
"""),
    (3, 3, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.5-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.08+.108*v.j);"
    "v.d=1.78-.073*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=.14+.52*Math.max(0,1-v.u*2);"
    "v.b=v.a+477*v.u;"
    "v.x=v.r*Math.cos(v.b);"
    "v.y=.086+.029*v.j+.28*v.e;"
    "v.z=v.r*Math.sin(v.b);"
    "v.turn=v.b;"
    "v.frame=(v.u<0.18?0:(v.u<0.37?1:(v.u<0.53?2:(v.u<0.82?3:(v.u<0.94?4:(v.u<0.98?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cotton_spin",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cotton_spin"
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
                "max_lifetime": "2.5-v.emitter_age"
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
