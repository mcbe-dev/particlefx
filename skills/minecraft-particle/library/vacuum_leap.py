"""공기 디딤 · 전방 아래의 공기가 한 점으로 눌렸다가 시전자 주위를 따라 위로 크게 휘며 튕깁니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 4.98, 'height': 3.85, 'focus_z': 1.36, 'body': True, 'floor': 0, 'every': 1.84}
SECONDS = 3.68
COLORS = {'k': '223136', 'a': '1b5959', 'b': '168e79', 'c': '31d5a2', 'd': '95fba9', 'e': 'e7ffbd', 'f': 'fffff6'}
TILES = [
    (2, 4, """
.edca.
"""),
    (1, 4, """
.feedc.
edccbaa
"""),
    (2, 4, """
.ed..c
d...ba
"""),
    (3, 4, """
c..a
"""),
    (4, 4, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.7-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.11+.108*v.i);"
    "v.d=0.76;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.63-.51*v.s+.79*v.e*v.e);"
    "v.y= .52-.13*v.s+1.29*v.u*v.u;"
    "v.z=2.77-1.31*v.u;"
    "v.turn=v.hand*(18+91*v.u);"
    "v.frame=(v.u<0.19?0:(v.u<0.43?1:(v.u<0.63?2:(v.u<0.81?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.13+.19*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:vacuum_leap",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/vacuum_leap"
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
                "max_lifetime": "1.7-v.emitter_age"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 50,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            }
        }
    }
}
