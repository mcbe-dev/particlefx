"""우편 도착 · 머리 위에서 붉은 봉인이 풀리고 편지지가 봉투 밖으로 올라옵니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.16}
SECONDS = 4.32
COLORS = {'k': '2e1b24', 'a': '663737', 'b': '99623e', 'c': 'c6894d', 'd': 'e6b86f', 'e': 'ffdf9e', 'f': 'fff3ce', 'g': 'ae2839', 'x': 'f04d36'}
TILES = [
    (6, 8, """
.dedd.
.cbbc.
"""),
    (1, 1, """
...............
...............
...............
...............
...............
...............
.aaaaaaaaaaaaa.
abeeeeeeeeeeeba
aecbeeeeeeebcea
aeecbbeeebbceea
adddbbgggbbddda
adddcgxfxgcddda
adcccbgxgbcccda
acddccbbbccddca
.aaaaaaaaaaaaa.
"""),
    (1, 1, """
......bbb......
.....bdeeb.....
....bdfffeb....
...bdfffffeb...
..bdfffffffeb..
.bdfffffffffeb.
abcccccccccccba
aebaaaaaaaaabea
aeebaaaaaaabeea
aeeebbbaabbbeea
addddcbbbcdddda
adddcdeeedcddda
adccdeeeeedccda
acdeeeeeeeeedca
.aaaaaaaaaaaaa.
"""),
    (1, 1, """
...............
...............
...............
...ccccccccc...
...cfffffffc...
...cfbbbfffc...
abcccccccccccba
aebaaaaaaaaabea
aeebaaaaaaabeea
aeeebbbaabbbeea
addddcbbbcdddda
adddcdeeedcddda
adccdeeeeedccda
acdeeeeeeeeedca
.aaaaaaaaaaaaa.
"""),
    (1, 1, """
...ccccccccc...
...cfffffffc...
...cfbbbfffc...
...cfffffffc...
...cfbbbbffc...
...cfffffffc...
abcccccccccccba
aebaaaaaaaaabea
aeebaaaaaaabeea
aeeebbbaabbbeea
addddcbbbcdddda
adddcdeeedcddda
adccdeeeeedccda
acdeeeeeeeeedca
.aaaaaaaaaaaaa.
"""),
    (3, 7, """
..d......e..
.....c.....
..c.....b..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 18, 18)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.85;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=0;"
    "v.y=2.26+.05*v.s;"
    "v.z=0;"
    "v.turn=v.u<.23?7*Math.sin(1440*v.u):0;"
    "v.frame=v.u<.035?0:(v.u<.31?1:(v.u<.376?2:(v.u<.45?3:(v.u<.85?4:(v.u<.91?3:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.86):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sealed_mail",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sealed_mail"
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
                "max_lifetime": 2.02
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
                    "0.5625*v.size",
                    "0.5625*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 18,
                    "texture_height": 108,
                    "uv": [
                        "v.flip<0?18:0",
                        "18*v.frame"
                    ],
                    "uv_size": [
                        "18*v.flip",
                        18
                    ]
                }
            }
        }
    }
}
