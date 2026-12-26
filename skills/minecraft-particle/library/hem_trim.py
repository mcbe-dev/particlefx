"""옷단 자르기 · 발밑에서 부르면 허리선을 따라 가위가 지나간 자리에 남색 천 오라기가 하나씩 잘려 떨어집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.78}
SECONDS = 3.56
COLORS = {'a': '2b4466', 'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8'}
TILES = [
    (1, 1, """
ddd
ccb
bbb
aaa
"""),
    (1, 1, """
ecd
cc.
.b.
.a.
"""),
    (1, 1, """
dcb
cb.
.a.
"""),
    (1, 1, """
.cc
bba
.a.
"""),
    (2, 2, """
c.
.b
"""),
    (2, 2, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.64-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.064*v.j);"
    "v.d=.75+.1*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.48*Math.sin(40*v.j)+.12*v.u*Math.cos(v.a);"
    "v.y=.77-.67*v.u*v.u;"
    "v.z=.37*Math.cos(40*v.j)+.09*v.u;"
    "v.turn=v.hand*240*v.u*v.u;"
    "v.frame=Math.min(5,Math.floor(v.u*6));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hem_trim",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hem_trim"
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
                "max_lifetime": "1.64-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 36,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
