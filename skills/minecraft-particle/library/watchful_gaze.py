"""은신 발각 · 머리 위의 호박색 눈이 열리고 좌우를 살핀 뒤 감깁니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.12}
SECONDS = 4.24
COLORS = {'k': '251729', 'a': '51203a', 'b': '982d35', 'c': 'df4b27', 'd': 'fa9227', 'e': 'ffd06a', 'f': 'fff6cf'}
TILES = [
    (2, 8, """
..abbbbbbbba..
....aaaaaa....
"""),
    (2, 7, """
...acddddca...
.bcdeeeeeedcb.
.aabbccccbbaa.
"""),
    (1, 5, """
.....aaaaa.....
...abbdddbba...
..adffffffeca..
.adfffckkcfecb.
aefeedkfkkeecca
.aceebkkkbecba.
..abddddddcba..
....abbbbba....
"""),
    (1, 5, """
.....aaaaa.....
...abbdddbba...
..adffffffeca..
.adffckkcefecb.
aefedkfkkeeecca
.acebkkkbeecba.
..abddddddcba..
....abbbbba....
"""),
    (1, 5, """
.....aaaaa.....
...abbdddbba...
..adffffffeca..
.adffefckkcecb.
aefeeedkfkkecca
.aceeebkkkbcba.
..abddddddcba..
....abbbbba....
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
    "v.d=1.76;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=0;"
    "v.y=2.19+.055*v.s;"
    "v.z=0;"
    "v.turn=0;"
    "v.frame=v.u<.05?0:(v.u<.1?1:(v.u<.23?2:(v.u<.43?3:(v.u<.49?2:(v.u<.69?4:(v.u<.87?2:(v.u<.94?1:0)))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.87):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:watchful_gaze",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/watchful_gaze"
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
                "max_lifetime": 1.98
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
                    "texture_height": 90,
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
