"""발끝으로 긋는 호 · 한 발을 축으로 앞쪽을 넓게 쓸며 반짝이는 자주색 호를 긋습니다. 끝에서 폭이 줄고 마지막 궤적만 희게 남습니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.025}
SECONDS = 4.05
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'f': 'fff9f8'}
TILES = [
    (3, 4, """
deec
dcbb
"""),
    (2, 4, """
eddddc
ccbcbb
"""),
    (1, 3, """
.edddcc.
edccbbba
cbbaaa..
"""),
    (1, 4, """
efeeedc
ccddcb.
"""),
    (2, 4, """
d..c.
..b..
"""),
    (2, 4, """
c...a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.885-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.089+.094*v.j);"
    "v.d=0.817;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.b=24+16*v.j+21*v.e;"
    "v.x=.833*Math.cos(v.b);"
    "v.y=.026+.001*v.j;"
    "v.z=.833*Math.sin(v.b);"
    "v.turn=v.b-90-(v.yaw??0);"
    "v.frame=v.u<.11?0:v.u<.29?1:v.u<.6?(v.j<6?2:3):v.u<.86?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.017-.052*v.j):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:toe_swipe",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/toe_swipe"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.885-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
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
