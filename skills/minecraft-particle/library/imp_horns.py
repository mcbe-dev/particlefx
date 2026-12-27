"""악동의 뿔 · 정수리에서 두 뿔이 바깥으로 휘어 자랐다가 끝에 불이 붙으며 안쪽으로 말립니다."""
from pixels import sprite, strip

TAGS = ['magic']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2}
SECONDS = 4
COLORS = {'k': '351629', 'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2'}
TILES = [
    (2, 3, """
baa
kkk
"""),
    (2, 2, """
cb.
aba
akk
"""),
    (2, 1, """
.c.
cb.
ba.
akb
akk
"""),
    (2, 1, """
..d
.b.
cb.
ba.
akb
akk
"""),
    (2, 1, """
.edc
bb..
ca..
ab..
akk.
"""),
    (2, 3, """
e..a
b..k
"""),
    (2, 3, """
c.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.86-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(0.116);"
    "v.d=1.44;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.166+.059*v.s);"
    "v.y=1.817+.121*v.s;"
    "v.z=0.027;"
    "v.turn=v.hand*(11-16*v.s);"
    "v.frame=(v.u<0.12?0:(v.u<0.24?1:(v.u<0.4?2:(v.u<0.61?3:(v.u<0.83?4:(v.u<0.93?5:6))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.916):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:imp_horns",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/imp_horns"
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
                "max_lifetime": "1.86-v.emitter_age"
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
