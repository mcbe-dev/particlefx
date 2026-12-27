"""슈가 파우더 · 막 구운 간식 위로 흰 설탕가루가 내려앉고 뜨거운 부분에 닿은 자리부터 짙은 갈색으로 녹아듭니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.77, 'every': 2.39}
SECONDS = 4.78
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0', 'f': 'fffff8'}
TILES = [
    (3, 3, """
f
e
"""),
    (3, 3, """
fe
e.
"""),
    (2, 3, """
eee
fde
"""),
    (1, 2, """
.fee.
dedcc
fddba
"""),
    (1, 3, """
.dcd.
.bba.
"""),
    (2, 3, """
c.a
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
    "v.birth=2.25-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.075+.074*v.j);"
    "v.d=1.12+.13*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=Math.min(1,v.u/.41);"
    "v.x=.43*Math.cos(v.a)+.14*(1-v.r);"
    "v.y=.062+.54*(1-v.r*v.r);"
    "v.z=.21*Math.sin(v.a);"
    "v.turn=v.a*(1-v.r);"
    "v.frame=v.u<.2?0:v.u<.37?1:v.u<.51?2:v.u<.64?3:v.u<.77?4:v.u<.92?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.76):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sugar_dust",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sugar_dust"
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
                "max_lifetime": "2.25-v.emitter_age"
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
