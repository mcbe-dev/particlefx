"""모래도마뱀 · 모래와 섞여 있던 작은 도마뱀이 긴 꼬리를 좌우로 휘두르며 앞으로 달려갑니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.05}
SECONDS = 4.1
COLORS = {'k': '261e26', 'a': '513327', 'b': '8a502d', 'c': 'bb7141', 'd': 'df9e5b', 'e': 'ffd595', 'f': 'fff3ce'}
TILES = [
    (3, 4, """
.dee.
.eba.
..b..
"""),
    (2, 1, """
...dd...
..kddk..
..cdcb..
.b.cbb..
.dcdddcd
...cc...
..ccbdc.
.b.bb...
...b....
..c.....
"""),
    (2, 1, """
...dd...
..kddk..
..cdcb..
...cbb.c
.dcdddc.
...cc...
.dccbd..
...bb.c.
....b...
.....c..
"""),
    (2, 4, """
...cd...
....b...
......b.
...b....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.81;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.run=Math.clamp((v.u-.16)/.78,0,1);"
    "v.x=.28*Math.sin(720*v.run);"
    "v.y=0.025;"
    "v.z=-1.22+2.69*v.run;"
    "v.turn=90-v.h-52*Math.cos(720*v.run);"
    "v.frame=v.u<.15?0:(v.u>.91?3:1+Math.mod(Math.floor(22*v.u),2));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.98):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dune_skink",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dune_skink"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.93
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
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 48,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
