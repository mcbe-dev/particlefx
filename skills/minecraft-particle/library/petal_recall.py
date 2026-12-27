"""소환수 꽃잎 귀환 · 사라지는 소환수 주위에 분홍 꽃잎이 한 차례 맴돌고 바닥을 스치며 흰 빛으로 모입니다."""
# Spawn at the exact hit point. PREVIEW.floor gives the display height only.
from pixels import sprite, strip

TAGS = ['orbit', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.08, 'every': 1.88}
SECONDS = 3.76
COLORS = {'k': '291831', 'a': '482650', 'b': '70408c', 'c': 'a85fd3', 'd': 'e985ed', 'e': 'fbc5ff', 'f': 'fffff4'}
TILES = [
    (1, 2, """
...ed
.eccb
cbaa.
"""),
    (1, 3, """
.eed.
edcba
"""),
    (1, 3, """
.efed.
eedcba
"""),
    (1, 3, """
.e..d
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.time=v.t-(0.03);"
    "v.d=1.16+.31*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.angle=v.a+418*v.u;"
    "v.rad=.97-.84*v.e;"
    "v.x=v.rad*Math.cos(v.angle);"
    "v.y= .29*v.ca*v.l-.84*v.s+.29*v.u;"
    "v.z=v.rad*Math.sin(v.angle);"
    "v.turn=v.angle;"
    "v.frame=(v.u<0.24?0:(v.u<0.48?1:(v.u<0.67?2:(v.u<0.83?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:petal_recall",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/petal_recall"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.873
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 17
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.74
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
