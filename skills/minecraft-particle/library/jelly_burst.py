"""Mint slime splatters bounce twice and break into tiny flecks on the floor."""
from pixels import sprite, strip

TAGS = ['burst', 'cloud']
PREVIEW = {'width': 5.9, 'height': 4.1, 'body': True, 'floor': 0, 'every': 2.07}
SECONDS = 4.14

COLORS = {'a': '146b65', 'b': '209984', 'c': '44c899', 'd': '89efb7', 'w': 'e2ffd5'}


def texture():
    frames = []
    frames.append(sprite("""
........
..ddd...
.dwwcc..
.dwccb..
.ccbba..
..bba...
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...wd...
..dwdc..
..cccb..
...ba...
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...dwd..
..dcccb.
.abbba..
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
...dw...
...cb...
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
...db...
........
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
...c....
........
........
........
........
""".split(), COLORS))
    return strip(frames, 8, 8)


UPDATE = (
    "v.t=v.particle_age;"
    "v.k=v.particle_random_4;"
    "v.wait=0.24*v.particle_random_3;"
    "v.u=Math.clamp((v.t-v.wait)/(v.particle_lifetime-v.wait),0,1);"
    "v.seed=360*v.particle_random_1;"
    "v.alt=Math.mod(17*v.particle_random_3,1);"
    "v.d=Math.sqrt(v.particle_random_2);"
    "v.limit=Math.max(0,v.radius??2.05);"
    "v.show=v.t>=v.wait;"
    "v.angle=v.seed+9*Math.sin(v.u*180);"
    "v.r=v.limit*v.d*(1-(1-v.u)*(1-v.u));"
    "v.jump=v.u<0.5?2*v.u:(v.u<0.82?(v.u-0.5)/0.32:(v.u-0.82)/0.18);"
    "v.arc=4*v.jump*(1-v.jump);"
    "v.high=0.095+v.arc*(0.43+1.05*v.alt*Math.min(1,2*v.d))*(v.u<0.5?1:(v.u<0.82?0.46:0.14));"
    "v.tile=v.u>0.92?5:(v.k<0.42?3:(v.arc<0.34?2:(v.u<0.5?0:(v.u<0.82?1:4))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:jelly_burst",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/jelly_burst"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 124
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.57*(0.72+0.28*v.particle_random_4)+0.24*v.particle_random_3"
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
