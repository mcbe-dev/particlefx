"""날아온 팬레터 · 무대 아래서 종이비행기 세 대가 헤엄치듯 날아옵니다. 날개가 양옆으로 접혀 작은 붉은 봉인이 달린 편지가 됩니다."""
from pixels import sprite, strip

TAGS = ['trail', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.692}
SECONDS = 5.384
COLORS = {'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'g': 'f6797a', 'x': 'a53146'}
TILES = [
    (3, 5, """
...ee
ddebc
"""),
    (1, 4, """
.eeeeeedd
eedddccb.
.cccb....
"""),
    (1, 3, """
.eeeeeeeee
..ddeeeec.
...cdddcc.
..bcbbcc..
.....cc...
"""),
    (1, 4, """
.eeeeeed.
.deedccb.
.ddceecd.
cbb...ca.
"""),
    (2, 3, """
.eeeeee.
ededddcd
ddcddcdd
dddgxcdd
dddddddc
"""),
    (2, 3, """
eeeeeeed
ededdeec
ddeggeec
ddcgxcdd
dcdddeec
cccccccb
"""),
    (2, 4, """
.eed..d.
...gxc..
c...ecc.
"""),
    (2, 5, """
.c.....g
....b...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.552-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.062+.28*v.j);"
    "v.d=1.653;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.k=Math.clamp((v.u-.796)*4.8,0,1);"
    "v.x=v.hand*(1.346-.907*v.e)+.136*Math.sin(411*v.u);"
    "v.y=.313+.968*v.e+.271*Math.sin(482*v.u+v.a)-.321*v.k;"
    "v.z=1.043-.721*v.e;"
    "v.turn=v.hand*(23*Math.cos(456*v.u)+17);"
    "v.frame=(v.u<0.131?0:(v.u<0.266?1:(v.u<0.489?2:(v.u<0.637?3:(v.u<0.739?4:(v.u<0.879?5:(v.u<0.938?6:7)))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.732+.279*v.u):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:fan_letters",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/fan_letters"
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
                "max_lifetime": "2.552-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 96,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
