"""양 한 마리 · 한 마리씩 나타난 작은 양이 머리 위를 뛰어넘고 반대편에서 한 줌의 양털로 풀려납니다."""
from pixels import sprite, strip

TAGS = ['creature', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.33}
SECONDS = 4.66
COLORS = {'k': '241f36', 'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'f': 'fffdf0', 'g': '875c44', 'x': 'd0a780'}
TILES = [
    (5, 5, """
ee
da
"""),
    (1, 3, """
..eee..g..
.edeeeggx.
edeeedxkxg
.dddd.ggg.
.a..a.....
"""),
    (1, 3, """
..eee..x..
.efeeeggx.
efeeedxkxg
.eddc.ggg.
a....a....
"""),
    (1, 3, """
..eee..g..
.efefeggx.
efeeedxkxg
.dddd.ggg.
..a.a.....
"""),
    (2, 4, """
.e...d.
d.e..eb
..a..a.
"""),
    (4, 5, """
e..d
"""),
    (5, 5, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.19-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.09+.73*v.j);"
    "v.d=1.14;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.81-1.62*v.u;"
    "v.y=1.94+.47*v.s;"
    "v.z=.06*v.j;"
    "v.turn=16-32*v.u;"
    "v.frame=v.u<.09?0:v.u<.25?1:v.u<.57?2:v.u<.74?3:v.u<.86?4:v.u<.94?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.89):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dream_skip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dream_skip"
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
                "max_lifetime": "2.19-v.emitter_age"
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
                    "texture_height": 84,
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
