"""화살 녹이기 · 정면에서 붉게 달아오른 촉이 아래로 늘어져 녹고 작은 쇳물이 바닥에 튑니다."""
from pixels import sprite, strip

TAGS = ['drift', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.8}
SECONDS = 3.6
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '8493a1', 'x': 'd6e1de'}
TILES = [
    (2, 2, """
..x..
.xgx.
gxggg
.g.g.
..g..
"""),
    (2, 2, """
..e..
.exg.
degbd
.c.c.
..b..
"""),
    (3, 3, """
.dcb
edcb
.cc.
..a.
"""),
    (3, 2, """
.e.
.d.
ddb
eca
.b.
"""),
    (3, 3, """
.c.
.eb
.ca
"""),
    (2, 3, """
d...e.
.cdbb.
a.b.ba
"""),
    (1, 4, """
d...b..
..b...a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.66-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.08+.064*v.j);"
    "v.d=1.03;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.l=1-v.u;"
    "v.x=(.34*v.sa+.06*v.ca)*(1+.59*v.e);"
    "v.y=1.14-.99*Math.min(1,2.04*v.u*v.u)+.06*v.ca*v.l;"
    "v.z=1.14+.22*v.ca*v.e;"
    "v.turn=0;"
    "v.frame=(v.u<0.1?0:(v.u<0.22?1:(v.u<0.34?2:(v.u<0.56?3:(v.u<0.7?4:(v.u<0.82?5:6))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.97-.3*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:melt_parry",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/melt_parry"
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
                "max_lifetime": "1.66-v.emitter_age"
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
                    "texture_height": 70,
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
