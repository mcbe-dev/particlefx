"""두 목소리 · 서로 다른 높이에서 올라온 청록과 분홍 음표가 머리 위에서 만나 하나의 겹음표로 묶입니다."""
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.17}
SECONDS = 4.34
COLORS = {'b': '1e8466', 'c': '23ba7d', 'd': '68ed99', 'e': 'd7ffaf', 'f': 'fffff6', 'g': 'fa94ac', 'x': 'c54163'}
TILES = [
    (2, 2, """
.dc
.c.
db.
"""),
    (2, 2, """
.dd
.c.
ec.
bb.
"""),
    (2, 2, """
.gg
.x.
gg.
xx.
"""),
    (1, 2, """
.ddggg
.c...x
ec..gg
bb..xx
"""),
    (1, 2, """
.efgfg
.e...g
ed..gg
cb..gx
"""),
    (1, 3, """
e..g
b...x
"""),
    (2, 3, """
c.g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.03-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j<2?.119:.921);"
    "v.d=v.j<2?.817:.871;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j<2?v.hand*(.657-.542*v.u):0;"
    "v.y=v.j<2?1.334+.781*v.e+.149*v.hand*v.s:2.115+.169*v.e;"
    "v.z=0.114;"
    "v.turn=v.j<2?19*v.hand*v.s:0;"
    "v.frame=v.j<2?(v.u<.17?0:1+v.j):v.u<.13?3:v.u<.71?4:v.u<.9?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.14):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:singing_duet",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/singing_duet"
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
                "max_lifetime": "2.03-v.emitter_age"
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
