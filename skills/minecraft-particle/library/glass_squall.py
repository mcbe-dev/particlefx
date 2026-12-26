"""유리 모래폭풍 · 손에서 뿌린 모래가 부채꼴로 퍼지며 중간부터 투명한 유리 날로 굳어집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 5.77, 'height': 3.85, 'focus_z': 1.74, 'body': True, 'floor': 0, 'every': 1.72}
SECONDS = 3.44
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea', 'g': '77ddef', 'x': 'cdfffe'}
TILES = [
    (1, 1, """
..e
dc.
ba.
"""),
    (1, 1, """
.ed
dcc
bba
"""),
    (1, 1, """
...x
..xg
.ggb
ga..
"""),
    (1, 1, """
...x
..xg
.x.g
ggg.
"""),
    (1, 2, """
..g
.x.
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
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.24*v.r);"
    "v.d=.72+.35*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.x=.28*v.l+1.76*v.sa*v.u;"
    "v.y=1.08+.47*v.ca*v.u+.14*v.s;"
    "v.z=.71+(1.8+1.1*v.r)*v.u;"
    "v.turn=v.sa*147*v.l+29;"
    "v.frame=(v.u<0.13?0:(v.u<0.38?1:(v.u<0.57?2:(v.u<0.83?3:(v.u<0.92?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.8+.48*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:glass_squall",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/glass_squall"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.58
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
                    "texture_height": 36,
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
