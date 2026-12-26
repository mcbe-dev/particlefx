"""기름 튀기 · 고기가 불판에 닿은 자리에서 노란 기름이 짧게 튀고 작은 연기 타래가 군데군데 피어오릅니다."""
from pixels import sprite, strip

TAGS = ['burst', 'cloud']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.76, 'every': 1.65}
SECONDS = 3.3
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'g': 'a6a4aa', 'x': 'd1cdcb', 'y': 'fff8ef'}
TILES = [
    (3, 3, """
ed
dc
"""),
    (3, 3, """
d
c
"""),
    (3, 3, """
b
"""),
    (2, 2, """
.yx.
xxgg
.gg.
"""),
    (1, 2, """
..yx.
yx.xg
x..g.
.gg..
"""),
    (1, 2, """
..x..y
g..x..
..g...
"""),
    (2, 3, """
x..g
"""),
    (3, 3, """
g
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
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.05+.48*v.q);"
    "v.d=v.j<12?.34:.77;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(.16+.28*v.e)*Math.sin(v.a);"
    "v.y=v.j<12?.06+(.15+.21*v.q)*v.s:.04+.86*v.u*v.u;"
    "v.z=(.12+.23*v.e)*Math.cos(v.a);"
    "v.turn=v.a+78*v.u;"
    "v.frame=v.j<12?Math.min(2,Math.floor(3*v.u)):3+Math.min(4,Math.floor(5*v.u));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.63+.32*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sizzle_fat",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sizzle_fat"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.923
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.51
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
                    "texture_height": 64,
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
