"""딸꾹질 · 탄산을 마시자 가슴 아래에서 짧은 떨림이 올라오고 입 앞의 기포가 두 박자 간격으로 톡톡 터집니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.61}
SECONDS = 3.22
COLORS = {'a': '2b4466', 'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'f': 'ffffff'}
TILES = [
    (3, 3, """
ec
cb
"""),
    (2, 3, """
eddc
.bb.
"""),
    (2, 2, """
.fe.
e..c
d..b
.ba.
"""),
    (1, 2, """
..fe.
.e..c
d...b
.d.b.
"""),
    (1, 2, """
e...d
....
b..c.
"""),
    (2, 3, """
c..d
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
    "v.birth=1.47-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.09+.49*v.j);"
    "v.d=0.64;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=Math.min(1,v.u/.34);"
    "v.b=Math.max(0,(v.u-.38)/.62);"
    "v.x=.065*v.hand;"
    "v.y=1.06+.41*v.r+.32*v.b;"
    "v.z=.24+.11*v.r+.31*v.b;"
    "v.turn=0;"
    "v.frame=v.u<.19?0:v.u<.34?1:v.u<.53?2:v.u<.69?3:v.u<.83?4:v.u<.92?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.79+.19*v.j):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hiccup_pop",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hiccup_pop"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.47-v.emitter_age"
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
