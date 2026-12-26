"""꿀 채취 · 벌집의 채취구에서 꿀이 늘어진 뒤 목이 가늘어지며 굵은 방울이 떨어집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 1.14, 'every': 1.82}
SECONDS = 3.64
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be'}
TILES = [
    (3, 4, """
ccc
.b.
"""),
    (3, 3, """
cdc
dcc
.b.
.b.
"""),
    (3, 1, """
.cc.
.d.
.c.
.c.
eda
dcb
.a.
"""),
    (3, 2, """
.c.
...
.d.
edc
dcb
.a.
"""),
    (3, 3, """
.d.
edc
dcb
.a.
"""),
    (4, 4, """
dc
ba
"""),
    (4, 4, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.68-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.1+.23*v.j);"
    "v.d=0.92;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.drop=Math.max(0,(v.u-.44)/.56);"
    "v.x=v.j==0?0:.21*v.hand;"
    "v.y=-.13-.17*Math.min(1,2.3*v.u)-.76*v.drop*v.drop;"
    "v.z=0;"
    "v.turn=0;"
    "v.frame=(v.u<0.1?0:(v.u<0.24?1:(v.u<0.42?2:(v.u<0.5?3:(v.u<0.8?4:(v.u<0.94?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:honey_draw",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/honey_draw"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.68-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 70,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            }
        }
    }
}
