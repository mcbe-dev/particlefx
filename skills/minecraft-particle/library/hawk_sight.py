"""매의 낙인 · 가슴 높이에서 황금빛 눈꼬리가 펼쳐지고 가느다란 동공이 한 점을 조이며 감깁니다."""
# Spawn at the hit. PREVIEW.floor only raises the example above the grid.
from pixels import sprite, strip

TAGS = ['icon', 'magic']
PREVIEW = {'width': 4.24, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.23, 'every': 1.77}
SECONDS = 3.54
COLORS = {'k': '3e2427', 'a': '754132', 'b': 'ae6231', 'c': 'de933c', 'd': 'fac855', 'e': 'fff3a0', 'f': 'ffffff', 'g': '5a3729', 'x': 'ef6a40'}
TILES = [
    (4, 7, """
...eee...
.dcbabbd.
...aba...
"""),
    (2, 6, """
ee.........ee
.dec.....ced.
..ceededecb..
...cckcccc...
....aaaab....
"""),
    (1, 5, """
fff.........fff
.eedc.....cdee.
..dbefeeefebd..
...ceddkddec...
....bxkkkxb....
.....bxkxb.....
......bbb......
"""),
    (1, 7, """
..e.........e..
...dee...eed...
....ccdkdcc....
.....abxba.....
"""),
    (5, 8, """
..d..d.
...ab..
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
    "v.d=1.32;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=0;"
    "v.y=.034*v.s;"
    "v.z=0;"
    "v.turn=0;"
    "v.frame=(v.u<0.09?0:(v.u<0.18?1:(v.u<0.7?2:(v.u<0.84?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.15):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hawk_sight",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hawk_sight"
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
                "max_lifetime": 1.63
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
