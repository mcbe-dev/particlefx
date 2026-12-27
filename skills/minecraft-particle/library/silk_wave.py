"""비단 소매춤 · 양손에서 연분홍 비단이 피어오르며 한쪽을 높이 들 때 반대쪽이 낮아집니다. 마지막엔 양쪽이 동시에 가라앉습니다."""
from pixels import sprite, strip

TAGS = ['trail', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.161}
SECONDS = 4.322
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9'}
TILES = [
    (3, 4, """
dcc
dcb
"""),
    (2, 3, """
.edd.
dccba
cccb.
"""),
    (1, 3, """
eedddc.
dccbccc
.bbbccb
"""),
    (1, 3, """
.eedddc
dcccccc
.ccbbbc
...bbb.
"""),
    (1, 3, """
c..dcc.
.bb..ca
..a....
"""),
    (2, 4, """
d...b
.b...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.021-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.114+.143*v.i);"
    "v.d=0.817;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=(v.i+.86*v.e)/6;"
    "v.x=v.hand*(.412+.598*Math.sin(v.r*181));"
    "v.y=1.126+.523*Math.sin(v.r*379)*v.hand-.316*v.u*v.u;"
    "v.z=.191+.141*Math.sin(v.r*360);"
    "v.turn=v.hand*(78*Math.cos(379*v.r)-17);"
    "v.frame=(v.u<0.11?0:(v.u<0.24?1:(v.u<0.47?2:(v.u<0.66?3:(v.u<0.82?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.188):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:silk_wave",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/silk_wave"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.021-v.emitter_age"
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
