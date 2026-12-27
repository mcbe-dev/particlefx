"""공간 세척 · 전방의 검은 안개를 왼손의 하얀 파동이 가로지르며 닿은 자리부터 투명한 빛으로 지워냅니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'glow']
PREVIEW = {'width': 4.84, 'height': 3.85, 'focus_z': 1.29, 'body': True, 'floor': 0, 'every': 2.11}
SECONDS = 4.22
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff'}
TILES = [
    (1, 3, """
.bbaa.
aaakk
"""),
    (1, 3, """
.ddcba
cbaaak
"""),
    (1, 3, """
.ffe.
eedcb
"""),
    (1, 3, """
.ed..c
d..a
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
    "v.birth=1.97-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.13+.054*v.j);"
    "v.d=0.87;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=-.91+.146*v.j+.13*v.sa*v.s;"
    "v.y= .93+.33*v.ca+.46*v.u*v.u;"
    "v.z=2.23+.38*v.sa*v.e;"
    "v.turn=v.sa*(11+69*v.u);"
    "v.frame=(v.u<0.14?0:(v.u<0.31?1:(v.u<0.48?2:(v.u<0.74?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.29+.16*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:warp_sweep",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/warp_sweep"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.97-v.emitter_age"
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
                    "texture_height": 40,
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
