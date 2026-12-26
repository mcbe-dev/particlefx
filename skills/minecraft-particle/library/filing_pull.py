"""자력 흡수 · 흩어진 쇳조각이 땅에서 일어나 손앞으로 휘어 들고 모이는 순간 하얗게 달아오릅니다."""
from pixels import sprite, strip

TAGS = ['drift', 'glow']
PREVIEW = {'width': 5.43, 'height': 3.85, 'focus_z': 1.57, 'body': True, 'floor': 0, 'every': 1.61}
SECONDS = 3.22
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff'}
TILES = [
    (2, 2, """
..ca
cca.
ba..
"""),
    (1, 2, """
..dc.
.cbca
bba..
"""),
    (1, 2, """
.edd.
ecbc
.ba.
"""),
    (1, 2, """
.ffe.
fedc
.dc.
"""),
    (2, 2, """
.f.
efe
.e.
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
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.23*v.r);"
    "v.d=.76+.28*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.x=.36+(1.52*v.ca-.36)*v.l*v.l+.48*v.sa*v.s;"
    "v.y=.115+.96*v.u+.18*v.s*v.r;"
    "v.z=1.0+(1.6+.85*v.sa)*v.l;"
    "v.turn=v.ca*145*v.l+154*v.u;"
    "v.frame=(v.u<0.21?0:(v.u<0.43?1:(v.u<0.69?2:(v.u<0.84?3:(v.u<0.94?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.62+.36*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:filing_pull",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/filing_pull"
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
                "max_lifetime": 1.47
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
