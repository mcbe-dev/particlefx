"""왕좌 쟁탈 성공 · 세 갈래의 금빛이 모여 작은 왕관이 되고 머리에 내려앉는 순간 양 끝의 보석이 튑니다."""
from pixels import sprite, strip

TAGS = ['glow', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.1}
SECONDS = 4.2
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': 'f54769', 'x': '68e0e6'}
TILES = [
    (4, 4, """
db
bc
"""),
    (3, 3, """
.ef.
fed
.ca.
"""),
    (1, 2, """
...e...
e..d..e
cbcdcbb
.dgxdc.
.bbba..
"""),
    (1, 2, """
...f...
e.ede.e
dddcddd
.egxgd.
.cccbb.
.dedcd.
"""),
    (1, 2, """
...e...
d.dcd.d
dcdcccc
.dgxgc.
.bbbbc.
"""),
    (1, 4, """
d..d..c
.b...b.
"""),
    (3, 3, """
.x.
xfx
.c.
"""),
    (3, 4, """
e..c
"""),
    (4, 4, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.96-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j<3?.163:v.j==3?.68:.92);"
    "v.d=v.j<3?.52:v.j==3?1.06:.68;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j<3?.638*(v.j-1)*(1-v.u):v.j==3?0:v.hand*(.18+.37*v.e);"
    "v.y=v.j<3?1.94+.33*v.u+.24*v.s:v.j==3?1.967+.31*(1-Math.min(1,v.u*4))+.048*v.s:1.991+.27*v.s-.22*v.u*v.u;"
    "v.z=0.04;"
    "v.turn=0;"
    "v.frame=v.j<3?(v.time<.48?1:0):v.j==3?(v.u<.13?2:v.u<.37?3:v.u<.78?4:v.u<.9?3:5):v.u<.47?6:v.u<.8?7:8;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==3?1.17:.84):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crown_claim",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/crown_claim"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.96-v.emitter_age"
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
                    "texture_height": 90,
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
