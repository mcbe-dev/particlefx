"""달걀 깨기 · 그릇 위에서 양 갈래로 껍질이 갈라지고 그 사이로 노른자가 톡 떨어져 터집니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.52, 'every': 1.42}
SECONDS = 2.84
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0', 'f': 'fffff8', 'g': 'ffa920', 'x': 'ffd639', 'y': 'f1750b'}
TILES = [
    (3, 3, """
..ee.
.feed
feedd
eedcc
.dcba
"""),
    (3, 3, """
.ee..
fedd.
eedc.
.c.b.
.a...
"""),
    (3, 4, """
ed...
fed..
e..d.
...b.
"""),
    (4, 5, """
e..
..b
"""),
    (4, 4, """
.xx.
xggg
gggy
.yy.
"""),
    (4, 4, """
.x.
xgg
ggy
.y.
"""),
    (2, 5, """
.xxgggg.
ggyggygy
"""),
    (1, 5, """
gg..gg..y
"""),
    (3, 5, """
g...y
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=1.28-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j==2?.32:.12);"
    "v.d=0.75;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.r=Math.clamp((v.u-.24)*3,0,1);"
    "v.x=v.j==2?0:v.hand*(.115+.26*v.r);"
    "v.y=v.j==2?-.43*Math.min(1,v.u*v.u/.3721):.1*v.s;"
    "v.z=0;"
    "v.turn=v.j==2?0:48*v.hand*v.r;"
    "v.frame=v.j==2?(v.u<.34?4:v.u<.61?5:v.u<.77?6:v.u<.91?7:8):(v.u<.27?0:v.u<.65?1:v.u<.84?2:3);"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:egg_crack",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/egg_crack"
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
                "max_lifetime": "1.28-v.emitter_age"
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
                    "texture_height": 108,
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
