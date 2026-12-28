"""파편 폭풍 · 오른손에서 돌던 수정 조각이 전방의 회오리로 커졌다가 일제히 앞으로 뻗습니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'trail']
PREVIEW = {'width': 6.12, 'height': 3.85, 'focus_z': 1.91, 'body': True, 'floor': 0, 'every': 2.15}
SECONDS = 4.3
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff'}
TILES = [
    (1, 2, """
...ee
..edc
cba..
"""),
    (1, 2, """
.eee.
edcba
dcba.
"""),
    (1, 3, """
..efd.
dc..ba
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
    "v.birth=2.01-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.12+.052*v.j);"
    "v.d=0.88;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.theta=v.a+571*v.u;"
    "v.rad=.19+.61*v.s;"
    "v.storm=Math.max(0,(v.u-.53)/.47);"
    "v.x=.39*v.l+v.rad*Math.cos(v.theta);"
    "v.y=1.29+v.rad*Math.sin(v.theta);"
    "v.z=1.16+.73*v.e+1.97*v.storm;"
    "v.turn=v.theta;"
    "v.frame=(v.u<0.14?0:(v.u<0.39?1:(v.u<0.61?2:(v.u<0.82?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.13-.21*v.q):0;"
    "v.reach=(.63+.37*v.e);"
    "v.x=v.x*v.reach;"
    "v.y=1.68+(v.y-1.68)*v.reach;"
    "v.z=v.z*v.reach;"
    "v.size=v.size*v.reach;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:shatter_storm",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/shatter_storm"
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
                "max_lifetime": "2.01-v.emitter_age"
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
