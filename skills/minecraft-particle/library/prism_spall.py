"""유리 파쇄 · 한 점에서 쪼개진 청록색 유리 조각이 돌면서 빛을 반사하고 흩어집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.45}
SECONDS = 2.9
COLORS = {'k': '142c4f', 'a': '19557a', 'b': '178dad', 'c': '20b3c7', 'd': '59e0ec', 'e': 'b8fff5', 'f': 'ffffff', 'g': 'b19bee', 'x': 'e0d7ff'}
TILES = [
    (3, 3, """
..f.
.efe
..d.
"""),
    (2, 1, """
.....f
....fe
...fed
..fecd
.fedb.
.ecb..
.db...
c.....
"""),
    (2, 1, """
....e
...ed
..edd
..ec.
.ec..
.d...
c....
"""),
    (3, 2, """
...f
..fe
..e.
.d..
.b..
"""),
    (3, 3, """
..g
.xg
.g.
b..
"""),
    (3, 3, """
..e
..d
.b.
"""),
    (3, 4, """
..e
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.08+.079*v.particle_random_3);"
    "v.d=.74+.23*v.particle_random_4;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=.52+.83*v.q;"
    "v.x=(.08+v.r*v.e)*Math.cos(v.a);"
    "v.y=.88+(.08+.59*v.e)*Math.sin(v.a)-.66*v.u*v.u;"
    "v.z=(v.particle_random_2-.5)*1.44*v.e;"
    "v.turn=v.a+(v.particle_random_2-.5)*347*v.u;"
    "v.frame=v.u<.09?0:(v.u<.25?1:(v.u<.8?(Math.mod(Math.floor(v.u*10+v.j),4)+1):(v.u<.94?5:6)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.58+.53*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:prism_spall",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/prism_spall"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.873
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 17
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.31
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
