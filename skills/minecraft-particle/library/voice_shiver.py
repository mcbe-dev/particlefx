"""떨리는 첫마디 · 입 옆의 작은 음표가 앞뒤로 떨리고 자신감을 되찾으면 구불구불하던 음표가 반듯하게 펴집니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.8}
SECONDS = 3.6
COLORS = {'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee'}
TILES = [
    (2, 2, """
.ed.
.cc.
dc..
bb..
"""),
    (1, 1, """
..eed.
..c...
..c...
.cc...
dbb...
"""),
    (1, 1, """
...edd
..c...
...c..
..c...
.bc...
cc....
"""),
    (1, 1, """
...eed
.cc...
...c..
.cc...
..c...
cbc...
"""),
    (1, 1, """
..ee.
....d
...c.
.cb..
c....
"""),
    (1, 2, """
e...d.
..b..
b....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.463;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=Math.clamp((v.u-.61)*2.57,0,1);"
    "v.x=-.132-.449*v.e+.049*Math.sin(2471*v.u)*(1-v.u);"
    "v.y=1.449+.273*v.e+.13*v.r*v.r;"
    "v.z=0.338;"
    "v.turn=17*Math.sin(2107*v.u)*(1-v.u);"
    "v.frame=v.u<.21?3:v.u<.34?4:v.u<.52?3:v.u<.69?2:v.u<.86?1:v.u<.95?0:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.045):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:voice_shiver",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/voice_shiver"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.66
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
                    "texture_height": 48,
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
