"""등유 보충 · 꺼진 랜턴에 기름이 한 방울씩 떨어지고 심지에서 짧은 불꽃이 일며 따스한 빛이 번집니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.53, 'every': 2.38}
SECONDS = 4.76
COLORS = {'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2', 'f': 'ffffff'}
TILES = [
    (3, 2, """
d.
cb
ba
"""),
    (3, 3, """
c
b
"""),
    (3, 3, """
b
"""),
    (2, 2, """
..d.
.ec.
.db.
.ba.
"""),
    (2, 1, """
..e.
.edb
.fdc
dcbb
.ba.
"""),
    (2, 1, """
.d..
.ed.
dfed
.ecb
.aa.
"""),
    (2, 2, """
.e.
efe
.d.
"""),
    (2, 3, """
d..e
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
    "v.birth=2.24-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(v.j<3?.08+.18*v.j:v.j==3?.77:.68+.061*v.j);"
    "v.d=v.j<3?.39:v.j==3?1.21:.63;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.j<4?0:.46*v.e*Math.cos(v.a);"
    "v.y=v.j<3?.67*(1-v.u*v.u):v.j==3?.09:.14+.37*v.e;"
    "v.z=v.j<4?0:.46*v.e*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=v.j<3?(v.u<.46?0:v.u<.8?1:2):v.j==3?(v.u<.1?3:v.u<.74?4+Math.mod(Math.floor(11*v.u),2):v.u<.9?6:8):v.u<.65?6:v.u<.87?7:8;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==3?1.26:.69):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lamp_refill",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/lamp_refill"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.24-v.emitter_age"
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
                    "texture_height": 72,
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
