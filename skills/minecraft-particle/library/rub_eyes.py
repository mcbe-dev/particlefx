"""눈 비비기 · 양쪽 눈가가 번갈아 찡그려지며 작은 물기가 눈꼬리에 맺혔다가 사라집니다."""
from pixels import sprite, strip

TAGS = ['icon', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.69}
SECONDS = 3.38
COLORS = {'k': '241f36', 'a': '45425e', 'b': '686686', 'g': '7dc1ed', 'x': 'bdf6ff'}
TILES = [
    (1, 2, """
aaa
..b
"""),
    (1, 2, """
kbbk
.aa.
"""),
    (1, 1, """
.g.
xgg
.g.
"""),
    (1, 2, """
.x.
xg.
"""),
    (2, 2, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.55-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.09+.246*v.j);"
    "v.d=0.93;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=Math.max(0,2*v.u-1);"
    "v.x=v.hand*(.128+.027*Math.cos(1250*v.u)+.082*v.b);"
    "v.y=1.615+.039*Math.sin(1250*v.u)*(1-v.b)-.089*v.b;"
    "v.z=0.26;"
    "v.turn=v.hand*17*Math.sin(1390*v.u);"
    "v.frame=v.u<.51?Math.mod(Math.floor(11*v.u),2):v.u<.67?2:v.u<.89?3:4;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.69):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rub_eyes",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rub_eyes"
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
                "max_lifetime": "1.55-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 30,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
