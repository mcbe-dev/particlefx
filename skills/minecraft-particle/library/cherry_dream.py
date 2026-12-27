"""체리 향 딸꾹질 · 두 볼 옆에서 붉은 거품이 솟아 꼭지가 달린 체리 한 쌍으로 바뀐 뒤 톡 터집니다."""
from pixels import sprite, strip

TAGS = ['magic', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.8}
SECONDS = 3.6
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'g': '92c54b', 'x': '44853d'}
TILES = [
    (3, 3, """
db
cb
"""),
    (2, 2, """
.ed.
d..b
.ba.
"""),
    (2, 2, """
..g.
.gb.
dccc
.ba.
"""),
    (1, 1, """
..gg.
.x...
.ed..
dccb.
.ba..
"""),
    (1, 3, """
g...d
.c..b
"""),
    (2, 3, """
a.c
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
    "v.birth=1.66-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.13+.137*v.j);"
    "v.d=1.123;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.183+.197*v.e-.078*v.u*v.u);"
    "v.y=1.481+.316*v.e+.108*Math.abs(Math.sin(348*v.u));"
    "v.z=0.262;"
    "v.turn=v.hand*(21-44*v.u);"
    "v.frame=(v.u<0.17?0:(v.u<0.31?1:(v.u<0.44?2:(v.u<0.69?3:(v.u<0.79?4:(v.u<0.92?5:6))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.874):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cherry_dream",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cherry_dream"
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
                "max_lifetime": "1.66-v.emitter_age"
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
