"""귀까지 빨개짐 · 양쪽 귀가 빨개지더니 뜨거운 김이 양쪽에서 한 번씩 옆으로 새어 나와 위로 감깁니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.57}
SECONDS = 3.14
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'g': 'b5bcca', 'x': 'f6f6ef'}
TILES = [
    (3, 3, """
cb
ba
"""),
    (2, 2, """
.dc
dcb
.ba
"""),
    (2, 2, """
.ed.
dcbg
.bg.
"""),
    (2, 2, """
.xg.
xggg
.gg.
"""),
    (1, 2, """
.xxg.
xg..g
g..gg
.gg..
"""),
    (1, 3, """
x..g.
..g..
"""),
    (3, 3, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.43-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.08+.137*v.j);"
    "v.d=1.02;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=Math.clamp((v.u-.33)*1.5,0,1);"
    "v.x=v.hand*(.246+.43*(1-(1-v.r)*(1-v.r)));"
    "v.y=1.59+.55*v.r*v.r;"
    "v.z=.02;"
    "v.turn=v.hand*63*v.r;"
    "v.frame=v.u<.16?0:v.u<.33?1:v.u<.41?2:v.u<.56?3:v.u<.74?4:v.u<.89?5:6;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ear_steam",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ear_steam"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.43-v.emitter_age"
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
                    "texture_height": 56,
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
