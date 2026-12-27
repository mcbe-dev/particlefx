"""목숨 추가 · 허리 양쪽에서 반쪽 하트가 솟아 머리 위에서 맞춰지고 흰 빛이 안쪽부터 붉은색으로 채워집니다."""
from pixels import sprite, strip

TAGS = ['icon', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.11}
SECONDS = 4.22
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'f': 'fffbf4'}
TILES = [
    (2, 2, """
..e.
.edc
.cba
"""),
    (2, 1, """
.cd.
dedd
dccb
.cbb
..bb
...b
"""),
    (2, 1, """
.ee.
efee
ffee
.eee
..ee
...e
"""),
    (2, 1, """
.cc.
eedc
edcc
.cbc
..cb
...b
"""),
    (1, 3, """
c...d
..b..
"""),
    (3, 3, """
d
"""),
    (2, 2, """
.e.
efe
.d.
"""),
    (2, 3, """
e..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.97-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(v.j<2?.11:.74+.083*v.i);"
    "v.d=v.j<2?1.54:.49;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=Math.min(1,2.59*v.u);"
    "v.x=v.hand*(v.j<2?.119+.37*(1-v.r)+.21*Math.sin(180*v.r):.27+.27*v.e);"
    "v.y=v.j<2?.91+1.24*v.r:2.13+.27*(2*v.i-3)*v.e;"
    "v.z=0.06;"
    "v.turn=0;"
    "v.frame=v.j<2?(v.u<.13?0:v.u<.38?1:v.u<.49?2:v.u<.83?3:v.u<.91?4:5):(v.u<.39?6:v.u<.76?7:5);"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<2?.96:.73):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:extra_life",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/extra_life"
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
                "max_lifetime": "1.97-v.emitter_age"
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
