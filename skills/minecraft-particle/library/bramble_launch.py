"""넝쿨 발사대 · 두 겹으로 말려 있던 넝쿨이 앞으로 한꺼번에 풀려나며 넓은 잎사귀가 떨어집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'creature']
PREVIEW = {'width': 5.62, 'height': 3.85, 'focus_z': 1.67, 'body': True, 'floor': 0, 'every': 2.08}
SECONDS = 4.16
COLORS = {'k': '202435', 'a': '41502b', 'b': '54873a', 'c': '8cbf40', 'd': 'dce860', 'e': 'fff1a8', 'f': 'fffff5'}
TILES = [
    (1, 2, """
..ddec.
.dbbaca
dccabca
db.bba.
.baa...
"""),
    (2, 2, """
..eedc
.dbaba
cd.bba
cb..a.
ba....
"""),
    (2, 2, """
...ed.
..eddc
.edcba
dbba..
a.....
"""),
    (2, 3, """
..edc
.dccb
baa..
"""),
    (3, 4, """
.dc
ba.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.94-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.11+.054*v.j);"
    "v.d=1.09;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.47+.28*v.s+.17*v.u);"
    "v.y=.27+(.42+.19*v.q)*v.s;"
    "v.z=.88+.13*v.i+2.05*v.e;"
    "v.turn=v.hand*(-146+254*v.e);"
    "v.frame=(v.u<0.21?0:(v.u<0.36?1:(v.u<0.68?2:(v.u<0.84?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.1-.3*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bramble_launch",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bramble_launch"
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
                "max_lifetime": "1.94-v.emitter_age"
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
                    "texture_height": 50,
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
