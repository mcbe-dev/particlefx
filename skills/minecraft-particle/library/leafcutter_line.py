"""잎꾼개미 행렬 · 앞선 일개미를 따라 잎 조각을 짊어진 개미들이 구불구불한 길을 지나갑니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.85}
SECONDS = 7.7
COLORS = {'k': '261e26', 'a': '513327', 'b': '8a502d', 'c': 'bb7141', 'd': 'df9e5b', 'e': 'ffd595', 'f': 'fff3ce', 'g': '367128', 'x': '77b63a', 'y': 'bfe348'}
TILES = [
    (2, 2, """
.b.
aba
.a.
.k.
"""),
    (1, 1, """
k.b.k
.aba.
k.k.k
.bbk.
.aka.
"""),
    (1, 1, """
.yxx.
ygxg.
.xggg
..ag.
k.b.k
.aka.
"""),
    (1, 1, """
..yxx
.yxgg
.xgga
k.ab.
.aba.
k.k.k
"""),
    (1, 3, """
.g...
..a..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=3.73-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.1+.228*v.j);"
    "v.d=2.15;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.dist=-1.55+3.1*v.u;"
    "v.x=.32*Math.sin(155*v.dist);"
    "v.y=0.024;"
    "v.z=v.dist;"
    "v.turn=90-v.h-34*Math.cos(v.dist*155);"
    "v.frame=v.u<.05?0:(v.u>.94?4:(Math.mod(v.j,3)==0?1:2+Math.mod(Math.floor(v.u*17),2)));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:leafcutter_line",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/leafcutter_line"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "3.73-v.emitter_age"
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
                    "0.25*v.size",
                    "0.25*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 40,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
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
