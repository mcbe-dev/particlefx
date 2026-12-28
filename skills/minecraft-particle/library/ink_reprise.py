"""먹빛 역류 · 앞에 흩어진 짙은 먹방울이 손으로 빠르게 끌려오며 색이 옅어지고 마지막 방울이 위로 갈라집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'magic']
PREVIEW = {'width': 5.22, 'height': 3.85, 'focus_z': 1.47, 'body': True, 'floor': 0, 'every': 1.81}
SECONDS = 3.62
COLORS = {'k': '291831', 'a': '482650', 'b': '70408c', 'c': 'a85fd3', 'd': 'e985ed', 'e': 'fbc5ff', 'f': 'fffff4'}
TILES = [
    (2, 2, """
.cb.
baa
akk
"""),
    (1, 2, """
..db.
.cbaa
baka.
"""),
    (1, 2, """
..ed.
dcaba
.ba..
"""),
    (1, 2, """
..ee.
.edbc
dc...
"""),
    (1, 2, """
..f..
ed..e
c...c
"""),
    (2, 3, """
e..d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.36*v.r);"
    "v.d=.75+.28*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.fan=Math.max(0,3.16*v.u-2.16);"
    "v.x=.26+v.sa*(.94*v.l*v.l+.46*v.fan);"
    "v.y=1.12+.62*v.ca*v.l-.15*v.s+.53*v.fan;"
    "v.z=1.03+1.96*v.l*v.l;"
    "v.turn=v.sa*(34+93*v.fan);"
    "v.frame=(v.u<0.14?0:(v.u<0.31?1:(v.u<0.54?2:(v.u<0.76?3:(v.u<0.91?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.63+.41*v.r):0;"
    "v.reach=(.72+.28*v.l*v.l);"
    "v.x=v.x*v.reach;"
    "v.y=1.68+(v.y-1.68)*v.reach;"
    "v.z=v.z*v.reach;"
    "v.size=v.size*v.reach;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ink_reprise",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ink_reprise"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.673
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 13
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.67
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
