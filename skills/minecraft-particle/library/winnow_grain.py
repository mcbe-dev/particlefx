"""곡식 키질 · 키를 흔드는 손 앞에서 곡식 낟알은 낮게 떨어지고 가벼운 겨만 높이 흩어집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.42}
SECONDS = 2.84
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0'}
TILES = [
    (2, 2, """
dc
ba
"""),
    (2, 2, """
ec
da
"""),
    (2, 2, """
d
"""),
    (1, 1, """
.e..
..d.
...d
"""),
    (1, 2, """
e..
.d.
"""),
    (2, 2, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.13*v.q);"
    "v.d=v.j<9?.52:.94;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(.09+.42*v.s)*Math.sin(v.a)+.18*v.u;"
    "v.y=.93+(v.j<9?.25*v.s:.6*v.s+.41*v.u)-.13*v.u;"
    "v.z=.49+.39*v.s+(v.j<9?0:.76*v.e);"
    "v.turn=v.a+220*v.u;"
    "v.frame=v.j<9?(v.u<.31?0:v.u<.87?1:2):(v.u<.49?3:v.u<.83?4:5);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:winnow_grain",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/winnow_grain"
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
                "max_lifetime": 1.28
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
                    "texture_height": 36,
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
