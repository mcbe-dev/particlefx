"""늑대 울음 · 검은 늑대의 두 귀와 하얀 이빨이 바람결에 한순간 드러난 뒤 입이 벌어지며 흩어집니다."""
from pixels import sprite, strip

TAGS = ['creature', 'magic']
PREVIEW = {'width': 4.73, 'height': 3.85, 'focus_z': 1.24, 'body': True, 'floor': 0, 'every': 1.61}
SECONDS = 3.22
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff'}
TILES = [
    (4, 6, """
c......c
bb....bb
bca..acb
..a..a..
"""),
    (2, 5, """
c.........c
cb.......bc
bbb.....bbb
.aee...eea.
..akkkkka..
...akaka...
"""),
    (1, 4, """
c...........c
bba.......abb
bcaa.....aacb
.aeed...deea.
..abkakakba..
...fakkkaf...
...ea...ae...
...e.....e...
"""),
    (2, 5, """
..a......a..
...de..ed...
..a......a..
...e....e...
..e......e..
"""),
    (3, 7, """
..a.....a.
...e...e..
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
    "v.d=1.14;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=0;"
    "v.y=1.19+.24*v.u;"
    "v.z=1.13+1.44*v.u;"
    "v.turn=0;"
    "v.frame=(v.u<0.13?0:(v.u<0.3?1:(v.u<0.63?2:(v.u<0.79?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.32):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:howl_draft",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/howl_draft"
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
                "max_lifetime": 1.47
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
