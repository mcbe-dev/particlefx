"""잠금 해제 · 잠겨 있던 황동 자물쇠의 고리가 튕겨 열리고 열쇠 구멍 옆으로 빛이 한 번 번쩍입니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.8}
SECONDS = 3.6
COLORS = {'k': '231d2a', 'a': '6e3721', 'b': 'a65821', 'c': 'dd8523', 'd': 'f2b640', 'e': 'ffdf7a', 'f': 'fffbe0', 'g': 'cedfe5', 'x': '65778e'}
TILES = [
    (5, 6, """
.eee.
.dcd.
.aba.
"""),
    (2, 1, """
............
....gggg....
...gfxxfg...
...gx..gx...
...gx..gx...
...gx..gx...
..effffffe..
.eddddddddc.
.ddeekkdddc.
.dcdckkcddc.
.dccbkkbcdc.
.cccdccdbca.
..bbaaaabb..
"""),
    (2, 1, """
....gggg....
...gfxxfg...
...gx..gx...
...gx..gx...
...gx.......
...gx.......
..effffffe..
.eddddddddc.
.ddeekkdddc.
.dcdckkcddc.
.dccbkkbcdc.
.cccdccdbca.
..bbaaaabb..
"""),
    (2, 1, """
...gggg.....
..gfxxfg....
..gx..gx..f.
..gx..gx.efe
..gx......f.
..gx........
..effffffe..
.eddddddddc.
.ddeekkdddc.
.dcdckkcddc.
.dccbkkbcdc.
.cccdccdbca.
..bbaaaabb..
"""),
    (3, 6, """
..d....e.
....e...
..d...d.
..a.....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.42;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=0;"
    "v.y=2.18+.05*v.s;"
    "v.z=0;"
    "v.turn=v.u<.37?4*Math.sin(2640*v.u):0;"
    "v.frame=v.u<.047?0:(v.u<.37?1:(v.u<.46?2:(v.u<.9?3:4)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.89):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:latch_click",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/latch_click"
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
                    "0.5*v.size",
                    "0.5*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 16,
                    "texture_height": 80,
                    "uv": [
                        "v.flip<0?16:0",
                        "16*v.frame"
                    ],
                    "uv_size": [
                        "16*v.flip",
                        16
                    ]
                }
            }
        }
    }
}
