"""뿌리 탐지 · 지면에 굵은 뿌리 한 줄이 생기고 곁뿌리가 옆으로 갈라져 뻗어 갑니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.86}
SECONDS = 5.72
COLORS = {'k': '261e26', 'a': '513327', 'b': '8a502d', 'c': 'bb7141', 'd': 'df9e5b', 'e': 'ffd595', 'f': 'fff3ce'}
TILES = [
    (3, 5, """
..c..
..da.
"""),
    (3, 4, """
..b...
..dc..
...ba.
..ba..
"""),
    (2, 3, """
.a.c...
..bda..
..cdaba
.ccba..
..ba...
"""),
    (1, 3, """
c...cb....
.a..dba..b
..cbcbabb.
...bda....
...aa.....
"""),
    (1, 4, """
a...c....
..b...a..
...aa....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.74-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.14*v.j);"
    "v.d=1.64+.17*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.114*Math.sin(v.j*89);"
    "v.y=0.023;"
    "v.z=-.98+.36*v.j;"
    "v.turn=90-v.h;"
    "v.frame=(v.u<0.1?0:(v.u<0.26?1:(v.u<0.39?2:(v.u<0.86?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.22):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sapwood_roots",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sapwood_roots"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.74-v.emitter_age"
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
                    "texture_height": 60,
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
