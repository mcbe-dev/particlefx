"""잭팟 · 당첨자의 양쪽 주머니에서 말린 금박이 높이 솟구쳐 조각마다 뒤집히며 천천히 떨어집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.09}
SECONDS = 4.18
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': 'e73b4b', 'x': 'f68c61'}
TILES = [
    (2, 2, """
dc
cb
"""),
    (2, 1, """
ef
da
ba
"""),
    (1, 1, """
.ed.
.cd.
ab..
"""),
    (2, 1, """
e
d
b
"""),
    (1, 2, """
d.c
"""),
    (2, 2, """
xg
gb
"""),
    (2, 2, """
x
g
"""),
    (2, 2, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09*v.q);"
    "v.d=1.19+.47*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.sign=v.particle_random_3<.5?-1:1;"
    "v.x=v.sign*(.34+(.38+.61*v.q)*v.e+.13*Math.sin(v.a+590*v.u)*v.u);"
    "v.y=.8+(.94+.79*v.particle_random_2)*Math.sin(v.u*180)-.67*v.u*v.u;"
    "v.z=(.17+.63*v.e)*Math.cos(v.a);"
    "v.turn=v.sign*(v.a+490*v.u);"
    "v.frame=v.u>.89?(v.j<11?4:7):v.j<11?Math.mod(Math.floor(v.u*14),4):5+Math.mod(Math.floor(v.u*11),2);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:jackpot_twist",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/jackpot_twist"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 16
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.95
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
                    "texture_height": 48,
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
