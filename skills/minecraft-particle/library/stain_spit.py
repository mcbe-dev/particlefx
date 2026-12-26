"""독즙 흩뿌리기 · 손에서 휘어 나간 독즙이 전방에 끈적하게 들러붙으며 기포를 내고 녹색 연기로 새어 나갑니다."""
from pixels import sprite, strip

TAGS = ['burst', 'cloud']
PREVIEW = {'width': 4.89, 'height': 3.85, 'focus_z': 1.32, 'body': True, 'floor': 0, 'every': 1.89}
SECONDS = 3.78
COLORS = {'k': '202435', 'a': '41502b', 'b': '54873a', 'c': '8cbf40', 'd': 'dce860', 'e': 'fff1a8', 'f': 'fffff5'}
TILES = [
    (2, 2, """
.dc.
dcb
.a.
"""),
    (1, 2, """
.edd.
dccba
.baaa
"""),
    (1, 2, """
..edc.
.edcd.
ddcbbc
.bbaa.
"""),
    (1, 2, """
..edd.
.db..c
.ccbbc
..aa..
"""),
    (1, 3, """
.dc..b
c..cb.
"""),
    (1, 3, """
.b..a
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
    "v.time=v.t-(.28*v.r);"
    "v.d=.89+.37*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.land=Math.min(1,v.u*2.46);"
    "v.fizz=Math.max(0,2.41*v.u-1.41);"
    "v.x=.32*v.l+v.sa*(.13+.75*v.land);"
    "v.y=1.07+.31*v.ca*v.land+.21*v.s+.53*v.fizz;"
    "v.z=.98+(1.36+.29*v.q)*v.land;"
    "v.turn=v.sa*(54*v.l+69*v.fizz);"
    "v.frame=(v.u<0.11?0:(v.u<0.4?1:(v.u<0.58?2:(v.u<0.75?3:(v.u<0.89?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.91+.28*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:stain_spit",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/stain_spit"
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
                "max_lifetime": 1.75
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
