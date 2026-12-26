"""담금질 · 뜨거운 날을 물에 넣은 자리에서 붉은빛이 사라지고 한 줄로 솟구친 수증기가 양옆으로 말립니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.65, 'every': 1.51}
SECONDS = 3.02
COLORS = {'a': '2b4466', 'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'f': 'ffffff', 'g': 'f4682e', 'x': 'ffd246'}
TILES = [
    (2, 3, """
xgg
gga
"""),
    (2, 2, """
xdc
dcb
cba
"""),
    (2, 2, """
ed.
edc
.db
.ca
"""),
    (1, 1, """
.fe..
edec.
e..dd
.ccb.
..b..
"""),
    (1, 1, """
.eed..
de..c.
c....d
..bbc.
...c..
"""),
    (1, 2, """
e...d
..c..
.b..d
"""),
    (2, 3, """
.d..
...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.37-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.065+.048*v.j);"
    "v.d=.65+.17*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=(v.j-4)*.11+.19*v.hand*v.u*v.u;"
    "v.y=.94*v.u;"
    "v.z=v.q*.17*v.e;"
    "v.turn=v.hand*(12+27*v.u);"
    "v.frame=Math.min(6,Math.floor(v.u*7));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:temper_dip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/temper_dip"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.37-v.emitter_age"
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
