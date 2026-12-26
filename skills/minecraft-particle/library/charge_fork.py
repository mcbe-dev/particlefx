"""갈라진 전극 · 장치 양쪽 끝에서 푸른 전하가 차오르고 짧은 전류가 가운데 틈을 두 번 건너며 자줏빛으로 바뀝니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.85, 'every': 1.77}
SECONDS = 3.54
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'f': 'ffffff', 'g': 'b58aff', 'x': 'd9a2ff'}
TILES = [
    (2, 2, """
de
ec
"""),
    (1, 1, """
.e.
efe
.e.
"""),
    (1, 1, """
.d.
ded
.d.
"""),
    (1, 1, """
..e.
.ef.
ee..
"""),
    (1, 1, """
..x.
.xx.
x...
"""),
    (2, 2, """
g.
.g
"""),
    (2, 2, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.63-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j<2?.123:.51+.35*Math.floor((v.j-2)/5)+.028*Math.mod(v.j+3,5));"
    "v.d=v.j<2?1.22:.21;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.j<2?v.hand*.43:.158*(Math.mod(v.j+3,5)-2);"
    "v.y=v.j<2?0:.049*v.hand;"
    "v.z=0.047;"
    "v.turn=0;"
    "v.frame=v.j<2?(v.u<.21?0:v.u<.42?1:v.u<.7?2:v.u<.93?5:6):v.u<.36?3:v.u<.83?4:5;"
    "v.flip=v.j<2?1:v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:charge_fork",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/charge_fork"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.63-v.emitter_age"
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
