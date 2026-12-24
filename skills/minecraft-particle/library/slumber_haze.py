"""Soft lilac curls hang in the air with drifting stars and crescent motes."""
from pixels import sprite, strip

TAGS = ['cloud', 'magic', 'glow']
PREVIEW = {'width': 5.9, 'height': 4.1, 'body': True, 'floor': 0, 'every': 3.07}
SECONDS = 6.14

COLORS = {'a': '574985', 'b': '856aca', 'c': 'ae91ee', 'd': 'dcc5ff', 'w': 'fff4cd'}


def texture():
    frames = []
    frames.append(sprite("""
........
..ddd...
.dcbbc..
.c..ac..
.c.dcc..
.bc.....
..bbc...
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...cc...
..cddb..
.cccbba.
..bbba..
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...c....
..cdc...
...b....
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
...w....
...w....
.wwwww..
..dwd...
..d.d...
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
...dc...
...cb...
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
...dd...
..dw....
.dw.....
.dw...d.
..dwwd..
...dd...
........
""".split(), COLORS))
    return strip(frames, 8, 8)


UPDATE = (
    "v.t=v.particle_age;"
    "v.k=v.particle_random_4;"
    "v.wait=0.45*v.particle_random_3;"
    "v.u=Math.clamp((v.t-v.wait)/(v.particle_lifetime-v.wait),0,1);"
    "v.seed=360*v.particle_random_1;"
    "v.alt=Math.mod(17*v.particle_random_3,1);"
    "v.d=Math.sqrt(v.particle_random_2);"
    "v.limit=(v.radius??2.0);"
    "v.show=v.t>=v.wait;"
    ""
    "v.angle=v.seed+62*v.u;"
    "v.r=v.limit*v.d*(1-Math.pow(1-v.u,7));"
    "v.high=0.22+Math.min(1,v.u*4)*(0.32+1.44*v.alt*Math.min(1,2*v.d))+0.16*Math.sin(v.seed+520*v.u);"
    "v.tile=(v.u>0.86||v.u<0.08)?4:(v.k>0.92?5:(v.k>0.78?3:(v.k<0.26?0:(v.k<0.55?1:2))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:slumber_haze",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/slumber_haze"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 122
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.36*(0.72+0.28*v.particle_random_4)+0.45*v.particle_random_3"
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
                "rotation": "v.k<0.26?Math.floor(v.u*6)*90:0"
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
