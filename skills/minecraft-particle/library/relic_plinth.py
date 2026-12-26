"""유물 봉납 · 제단 윗면 네 귀퉁이의 금속 홈이 안쪽으로 밀려나며 중앙의 유물을 고정합니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.84, 'every': 2}
SECONDS = 4
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3'}
TILES = [
    (2, 2, """
eda
dc.
ab.
"""),
    (1, 1, """
eeddd
dcaab
db...
cb...
ab...
"""),
    (1, 1, """
feddd
edaab
db...
cb...
ab...
"""),
    (1, 2, """
ed..b
c...
..a.
"""),
    (2, 3, """
e..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.86-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0.21);"
    "v.d=1.43;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.a2=45+90*v.j;"
    "v.r=.42+.31*(1-v.e);"
    "v.x=v.r*Math.cos(v.a2);"
    "v.y=0.026;"
    "v.z=v.r*Math.sin(v.a2);"
    "v.turn=v.a2-135-(v.yaw??0);"
    "v.frame=v.u<.09?0:v.u<.4?1:v.u<.79?2:v.u<.93?3:4;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:relic_plinth",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/relic_plinth"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.86-v.emitter_age"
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
            }
        }
    }
}
