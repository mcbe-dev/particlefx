"""순간 결빙 · 발밑 물웅덩이가 단숨에 얼어 여섯 갈래 눈 결정이 자랍니다. 뾰족한 끝이 먼저 부서져 나갑니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.41}
SECONDS = 4.82
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (3, 1, """
.......
.......
.......
.......
.......
.......
.......
.......
..de...
...ec..
...ec..
"""),
    (3, 1, """
.......
.......
.......
.......
.......
.......
f.efe.f
.d.fe.c
..ded..
...ec..
...ec..
"""),
    (3, 1, """
.......
.......
.......
.cef...
...ed..
.e.fe.e
f.efe.f
.d.fe.c
..ded..
...ec..
...ec..
"""),
    (3, 1, """
...f...
..efe..
.d.f.d.
.cefec.
...ed..
.e.fe.e
f.efe.f
.d.fe.c
..ded..
...ec..
...ec..
"""),
    (3, 1, """
...f...
..efe..
.d.f.d.
.cefec.
...ed..
.e.fe.e
...fe.f
.......
.......
.......
.......
"""),
    (3, 1, """
...f...
..efe..
.d.f.d.
.....c.
.......
.......
.......
.......
.......
.......
.......
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.birth=2.29-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.124+.081*v.j);"
    "v.d=1.63+.11*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.aq=60*v.j+30;"
    "v.x=Math.cos(v.aq)*.612;"
    "v.y=.022+.001*v.j;"
    "v.z=Math.sin(v.aq)*.612;"
    "v.turn=90-v.h+v.aq-90;"
    "v.frame=(v.u<0.09?0:(v.u<0.17?1:(v.u<0.28?2:(v.u<0.79?3:(v.u<0.89?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.52):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rime_star",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rime_star"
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
                "max_lifetime": "2.29-v.emitter_age"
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
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 84,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
