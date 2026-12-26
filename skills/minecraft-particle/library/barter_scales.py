"""거래 성립 · 상인 발밑에서 호출하면 머리 위 저울에 초록 보석이 올라가고 기울어진 두 접시가 평형을 이룹니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.74}
SECONDS = 3.48
COLORS = {'k': '241926', 'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': '7cfda0', 'x': '2ac480', 'y': '136e5b'}
TILES = [
    (8, 9, """
.de.
ecda
"""),
    (1, 2, """
........ee........
........dc........
........efdcdcc...
......dedc....e...
...ccdd.cb....ac..
...e....cb....ac..
...ac...cb....ac..
..ddc...cb..ecccda
..eca...cb...dbba.
.ecccda.cb....aa..
..dbba..cb........
...aa...cb........
........ed........
.......dccb.......
.......baaa.......
"""),
    (1, 2, """
........ee........
........dc........
........efdcdcc...
......dedc....e...
...ccdd.cb....gc..
...e....cb...xgy..
...ac...cb...xyk..
..ddc...cb..ecccda
..eca...cb...dbba.
.ecccda.cb....aa..
..dbba..cb........
...aa...cb........
........ed........
.......dccb.......
.......baaa.......
"""),
    (1, 2, """
........ee........
........dc........
...ccddeef........
...e....dcdc......
...ac...cb..dcc...
..ddc...cb....e...
..eca...cb....gc..
.ecccda.cb...xgy..
..dbba..cb...xyk..
...aa...cb..ecccda
........cb...dbba.
........cb....aa..
........ed........
.......dccb.......
.......baaa.......
"""),
    (1, 2, """
........ee........
........dc........
......deefdc......
...ccdd.dc..dcc...
...e....cb....e...
...ac...cb....gc..
..ddc...cb...xgy..
..eca...cb...xyk..
.ecccda.cb..ecccda
..dbba..cb...dbba.
...aa...cb....aa..
........cb........
........ed........
.......dccb.......
.......baaa.......
"""),
    (4, 8, """
..e......g.
...d.....x.
.....e.....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 20, 20)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.4;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=0;"
    "v.y=2.21+.04*v.s;"
    "v.z=0;"
    "v.turn=0;"
    "v.frame=(v.u<0.05?0:(v.u<0.28?1:(v.u<0.36?2:(v.u<0.48?3:(v.u<0.9?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.79):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:barter_scales",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/barter_scales"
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
                "max_lifetime": 1.6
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
                    "0.625*v.size",
                    "0.625*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 20,
                    "texture_height": 120,
                    "uv": [
                        "v.flip<0?20:0",
                        "20*v.frame"
                    ],
                    "uv_size": [
                        "20*v.flip",
                        20
                    ]
                }
            }
        }
    }
}
