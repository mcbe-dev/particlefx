"""급랭 분사 · 손앞의 하얀 서리가 아래를 향해 쏟아지고 땅에 닿은 자리부터 낮은 안개로 퍼집니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 4.52, 'height': 3.85, 'focus_z': 1.14, 'body': True, 'floor': 0, 'every': 1.84}
SECONDS = 3.68
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (4, 3, """
.e
df
.d
"""),
    (3, 3, """
.ee.
fde.
.dc.
"""),
    (2, 3, """
.fff.
eedee
.ddce
..ba.
"""),
    (1, 3, """
..eeed..
.eeffdd.
ededdcc.
.dcccccb
"""),
    (1, 3, """
..ed..d.
ce...ddc
.c..bb..
"""),
    (2, 4, """
.d...
c..b.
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
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.41*v.r);"
    "v.d=.81+.25*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.24+v.sa*(.11+.63*v.u*v.u);"
    "v.y=1.14-.96*Math.min(1,2.05*v.u)+.07*v.s;"
    "v.z=.69+1.18*v.e+.55*v.ca*v.u;"
    "v.turn=v.sa*28*v.u;"
    "v.frame=(v.u<0.11?0:(v.u<0.36?1:(v.u<0.5?2:(v.u<0.68?3:(v.u<0.88?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.74+.55*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:quench_fog",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/quench_fog"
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
                "max_lifetime": 1.7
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
                    "texture_height": 60,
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
