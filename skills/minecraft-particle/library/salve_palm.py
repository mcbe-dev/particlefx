"""손바닥 약기운 · 두 손의 작은 물방울을 가운데로 모아 한 덩이로 뭉친 뒤 앞사람 쪽으로 부드럽게 밀어냅니다."""
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 5.25, 'height': 3.85, 'focus_z': 1.49, 'body': True, 'floor': 0, 'every': 1.87}
SECONDS = 3.74
COLORS = {'k': '223136', 'a': '1b5959', 'b': '168e79', 'c': '31d5a2', 'd': '95fba9', 'e': 'e7ffbd', 'f': 'fffff6'}
TILES = [
    (2, 3, """
.cb.
ba.
"""),
    (2, 2, """
.ed.
dcba
.ba.
"""),
    (1, 2, """
.fee.
edcba
.cba.
"""),
    (1, 2, """
.fec.
edba
.ba.
"""),
    (2, 3, """
e..d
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
    "v.birth=1.73-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.11+.125*v.i);"
    "v.d=0.88;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.join=Math.clamp((v.t-.21)/.51,0,1);"
    "v.cast=Math.clamp((v.t-.81)/.53,0,1);"
    "v.x=v.hand*(.48-.44*v.join)+.15*v.sa*(1-v.join+.3*v.cast);"
    "v.y=1.15+.09*v.join+.13*v.sa*(1-v.join)+.17*v.cast;"
    "v.z=1.15+.17*v.ca*(1-v.join)+.15*v.join+1.75*v.cast;"
    "v.turn=v.ca*76*v.e;"
    "v.frame=(v.u<0.11?0:(v.u<0.31?1:(v.u<0.51?2:(v.u<0.71?3:(v.u<0.88?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
    "v.reach=(.62+.38*v.cast);"
    "v.x=v.x*v.reach;"
    "v.y=1.68+(v.y-1.68)*v.reach;"
    "v.z=v.z*v.reach;"
    "v.size=v.size*v.reach;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:salve_palm",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/salve_palm"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.73-v.emitter_age"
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
                    "texture_height": 48,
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
