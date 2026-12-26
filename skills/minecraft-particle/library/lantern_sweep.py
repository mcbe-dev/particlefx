"""경계등 수색 · 경비병 발밑에서 호출하면 좁은 등불 자국이 앞쪽 바닥을 좌우로 훑고 특정 지점에 잠시 머뭅니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 4.75, 'height': 3.85, 'focus_z': 1.25, 'body': True, 'floor': 0, 'every': 2.39}
SECONDS = 4.78
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be'}
TILES = [
    (1, 3, """
..cb..
d....c
"""),
    (1, 2, """
..ed..
dc..cb
d....b
"""),
    (1, 2, """
.deed.
db..bd
c....b
b....a
"""),
    (1, 2, """
..de..
.c..b.
b....a
"""),
    (1, 3, """
.d..c.
.....b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.25-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.11+.063*v.j);"
    "v.d=1.56;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=1+.285*v.j;"
    "v.b=43*Math.sin(432*Math.min(v.u,.75)-100);"
    "v.x=v.r*Math.sin(v.b);"
    "v.y=0.028;"
    "v.z=v.r*Math.cos(v.b);"
    "v.turn=-v.b-(v.yaw??0);"
    "v.frame=v.u<.1?0:v.u<.23?1:v.u<.78?2:v.u<.9?3:4;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.79+.17*v.j):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lantern_sweep",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/lantern_sweep"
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
                "max_lifetime": "2.25-v.emitter_age"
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
