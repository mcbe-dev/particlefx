"""폭포 안쪽 통과 · 쏟아지는 폭포 한가운데서 두 갈래 물줄기가 벌어져 어깨를 스치고 등 뒤에서 다시 모입니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.78}
SECONDS = 5.56
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (1, 2, """
.efe.
.ddc.
.cba.
"""),
    (1, 1, """
.efe.
edddc
.ebbc
.dbb.
.cb..
"""),
    (1, 2, """
..eed
eddd.
cbc.
.ab.
"""),
    (1, 3, """
e...d.
.c..b.
"""),
    (1, 3, """
d..c.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.66-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.111+.151*v.i);"
    "v.d=1.23+.13*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*(.32+.24*Math.sin(180*v.u));"
    "v.y=.103+2.19*(1-v.u*v.u);"
    "v.z=.844-1.72*v.u;"
    "v.turn=v.hand*16*Math.sin(360*v.u);"
    "v.frame=(v.u<0.12?0:(v.u<0.37?1:(v.u<0.65?2:(v.u<0.82?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.78+.17*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:waterfall_pass",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/waterfall_pass"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.66-v.emitter_age"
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
                    "texture_height": 40,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
