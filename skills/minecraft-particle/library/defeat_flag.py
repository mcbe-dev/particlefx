"""백기 들기 · 한쪽 손에서 흰 천의 매듭이 펼쳐지고 두 번 좌우로 흔들리던 깃발이 힘없이 아래로 기웁니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.11}
SECONDS = 4.22
COLORS = {'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'f': 'fffdf0', 'g': 'bc7e4a'}
TILES = [
    (3, 3, """
eed
dcg
..g
..g
"""),
    (2, 2, """
edddg
eeedg
.cccg
....g
....g
"""),
    (1, 1, """
ee...eeg
eedeeefg
ddedeeeg
.cdedddg
....cccg
.......g
.......g
"""),
    (1, 1, """
....eeeg
cedeeeeg
deeeeccg
eeedd..g
cbb....g
.......g
.......g
"""),
    (2, 3, """
edddg
.eedg
..ccg
....g
"""),
    (3, 4, """
d..c
...g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.768;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.612+.161*Math.sin(1073*v.u);"
    "v.y=1.203+.537*v.s;"
    "v.z=0.297;"
    "v.turn=29*Math.sin(v.u*1073)+51*Math.max(0,3*v.u-2);"
    "v.frame=v.u<.11?0:v.u<.21?1:v.u<.68?2+Math.mod(Math.floor(10*v.u),2):v.u<.81?3:v.u<.93?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.237):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:defeat_flag",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/defeat_flag"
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
                "max_lifetime": 1.97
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            }
        }
    }
}
