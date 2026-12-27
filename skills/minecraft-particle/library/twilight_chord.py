"""황혼의 화살 · 정면의 한 줄기 밝은 빛이 나선으로 감긴 두 가닥 잔광을 끌고 목표를 꿰뚫습니다."""
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 6.16, 'height': 3.85, 'focus_z': 1.92, 'body': True, 'floor': 0, 'every': 1.95}
SECONDS = 3.9
COLORS = {'k': '291831', 'a': '482650', 'b': '70408c', 'c': 'a85fd3', 'd': 'e985ed', 'e': 'fbc5ff', 'f': 'fffff4', 'g': 'f08b3c', 'x': 'ffd66d', 'y': 'fff4dc'}
TILES = [
    (2, 3, """
.fe.
dba.
"""),
    (1, 3, """
.eedc.
dccba.
"""),
    (1, 3, """
.yyxxg
xxgba.
"""),
    (2, 3, """
e..c
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.81-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.14+.054*v.j);"
    "v.d=0.73;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.theta=416*v.u+180*Math.mod(v.j,3);"
    "v.rad=Math.mod(v.j,3)==0?0:.29*v.s;"
    "v.x=v.rad*Math.cos(v.theta);"
    "v.y=1.31+v.rad*Math.sin(v.theta);"
    "v.z=1.16+2.72*v.e;"
    "v.turn=v.theta;"
    "v.frame=v.u<.62?(Math.mod(v.j,3)==0?2:(v.u<.23?0:1)):(v.u<.82?3:4);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:twilight_chord",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/twilight_chord"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 45
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.81-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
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
                }
            }
        }
    }
}
