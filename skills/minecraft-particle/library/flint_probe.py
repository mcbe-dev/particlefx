"""부싯돌 시험 · 불을 붙이지 못한 지점에서 부싯돌 조각과 가느다란 불똥이 한쪽으로 두 번 짧게 튑니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.12}
SECONDS = 2.24
COLORS = {'k': '351629', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2', 'f': 'ffffff', 'g': '95a4b8', 'x': '495268'}
TILES = [
    (2, 1, """
f
ed
c
b
"""),
    (2, 1, """
ed
c
b
"""),
    (2, 2, """
d
c
"""),
    (2, 2, """
c
"""),
    (1, 1, """
.g.
gxx
xkk
"""),
    (2, 2, """
gx
xx
"""),
    (2, 2, """
x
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
    "v.time=v.t-(v.q>.54?.21:0);"
    "v.d=.31+.16*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(.3+.65*v.q)*v.e;"
    "v.y=.07+(.07+.42*v.particle_random_3)*v.s;"
    "v.z=.35*v.u*Math.sin(v.a);"
    "v.turn=v.j<4?400*v.u:-76+135*v.u;"
    "v.frame=v.j<4?(v.u<.6?4:v.u<.82?5:6):(v.u<.23?0:v.u<.43?1:v.u<.71?2:3);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:flint_probe",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/flint_probe"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 0.98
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
                    "texture_height": 42,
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
