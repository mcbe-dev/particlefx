"""서리 홈 베기 · 오른손에서 뻗은 한기가 베인 자리를 타고 왼쪽 아래까지 얼렸다가 자잘한 얼음가루로 떨어집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 4.19, 'height': 3.85, 'focus_z': 0.98, 'body': True, 'floor': 0, 'every': 1.79}
SECONDS = 3.58
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (2, 2, """
...d
.ee.
cb..
"""),
    (1, 2, """
...ef.
..effe
.edde.
ddba..
"""),
    (1, 2, """
...ee.
.efecc
ddecba
dbbaa.
"""),
    (1, 2, """
.e..d.
.dc..a
b...c.
"""),
    (1, 3, """
.d.a.
...c.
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
    "v.birth=1.65-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.057*v.j);"
    "v.d=.67+.13*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.chip=Math.max(0,2.1*v.u-1.1);"
    "v.x=.71-.122*v.j+.17*v.sa*v.chip;"
    "v.y=1.38-.053*v.j+.11*v.s-.59*v.chip*v.chip;"
    "v.z=1.26+.57*Math.sin(v.j*16)+.23*v.ca*v.chip;"
    "v.turn=-6+168*v.ca*v.chip;"
    "v.frame=(v.u<0.09?0:(v.u<0.24?1:(v.u<0.54?2:(v.u<0.71?3:(v.u<0.87?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.08-.26*v.q):0;"
    "v.x=v.x*.61;"
    "v.y=1.68+(v.y-1.68)*.61;"
    "v.z=v.z*.61;"
    "v.size=v.size*.61;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:frost_notch",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/frost_notch"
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
                "max_lifetime": "1.65-v.emitter_age"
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
