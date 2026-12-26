"""이슬 압축포 · 손끝으로 모인 맑은 물방울이 한 줄기 물줄기로 압축돼 전방으로 뻗어 나갑니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 6.15, 'height': 3.85, 'focus_z': 1.92, 'body': True, 'floor': 0, 'every': 2.07}
SECONDS = 4.14
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (2, 2, """
..e.
.edc
.cb.
"""),
    (2, 2, """
.efc
fecc
.cba
"""),
    (1, 2, """
.fef.
feddc
dccbb
.aba.
"""),
    (2, 2, """
.e.
fed
.bc
"""),
    (3, 3, """
.d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.93-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.14+.046*v.j);"
    "v.d=1.11;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.intake=Math.max(0,1-2.35*v.u);"
    "v.shot=Math.max(0,(v.u-.43)/.57);"
    "v.span=v.intake+.29*v.shot*v.shot;"
    "v.x=.26+(.31*v.sa+.18*v.ca)*v.span;"
    "v.y=1.13+.34*v.ca*v.span;"
    "v.z=.94+.44*v.sa*v.intake+3.05*v.shot;"
    "v.turn=0;"
    "v.frame=(v.u<0.16?0:(v.u<0.36?1:(v.u<0.55?2:(v.u<0.89?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.74+.37*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dew_cannon",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dew_cannon"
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
                "max_lifetime": "1.93-v.emitter_age"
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
