"""A low rolling blanket of sour green bubbles, with small spores rising above the surface."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 5.9, 'height': 4.1, 'body': True, 'floor': 0, 'every': 2.78}
SECONDS = 5.56

COLORS = {'a': '425529', 'b': '709639', 'c': 'a4cb49', 'd': 'd5ed68', 'w': 'f8ffba'}


def texture():
    frames = []
    frames.append(sprite("""
........
..cddc..
.dwcccb.
.dc..ba.
.cb..ba.
.cbbbaa.
..baaa..
........
""".split(), COLORS))
    frames.append(sprite("""
........
...dd...
..dwwc..
.cdcccb.
.bccbbb.
..bbaa..
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...dc...
..dwcb..
..ccba..
...ba...
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...c....
..cwc...
...b....
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
...cc...
...ba...
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
..b..c..
.c....b.
........
.b....c.
..a..b..
........
........
""".split(), COLORS))
    return strip(frames, 8, 8)


UPDATE = (
    "v.t=v.particle_age;"
    "v.k=v.particle_random_4;"
    "v.wait=0.5*v.particle_random_3;"
    "v.u=Math.clamp((v.t-v.wait)/(v.particle_lifetime-v.wait),0,1);"
    "v.seed=360*v.particle_random_1;"
    "v.alt=Math.mod(17*v.particle_random_3,1);"
    "v.d=Math.sqrt(v.particle_random_2);"
    "v.limit=(v.radius??2.15);"
    "v.show=v.t>=v.wait;"
    ""
    "v.angle=v.seed+18*v.u+5*Math.sin(360*v.u+v.seed);"
    "v.r=v.limit*v.d*(1-Math.pow(1-v.u,6));"
    "v.high=0.16+(v.k>0.77?1.63*v.u*Math.min(1,1.85*v.d):0.24*v.alt+0.18*Math.sin(360*v.u+v.seed)*Math.sin(180*v.u)+0.18*Math.sin(180*v.u));"
    "v.tile=v.u>0.91?(v.k<0.32?5:4):(v.k>0.77?3:(v.u<0.16?2:(v.k<0.32?0:(v.k<0.58?1:2))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mire_spores",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mire_spores"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 156
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.02*(0.72+0.28*v.particle_random_4)+0.5*v.particle_random_3"
            },
            "minecraft:particle_initialization": {
                "per_update_expression": UPDATE
            },
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    "v.r*Math.cos(v.angle)",
                    "v.high",
                    "v.r*Math.sin(v.angle)"
                ],
                "rotation": "0"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "0.25*v.show",
                    "0.25*v.show"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 48,
                    "uv": [
                        0,
                        "8*(v.tile)"
                    ],
                    "uv_size": [
                        8,
                        8
                    ]
                }
            }
        }
    }
}
