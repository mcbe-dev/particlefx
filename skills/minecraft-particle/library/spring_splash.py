"""A splash of foam and droplets bursts from the impact point and falls back as ripples."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 5.9, 'height': 4.1, 'body': True, 'floor': 0, 'every': 1.58}
SECONDS = 3.16

COLORS = {'a': '246ab3', 'b': '369fe6', 'c': '65dafa', 'd': 'abf6ff', 'w': 'f7ffff'}


def texture():
    frames = []
    frames.append(sprite("""
........
...dd...
..dwwc..
.dwb.bc.
.dc..ba.
..cbba..
...aa...
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...d....
..dwb...
..dcc...
...b....
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
...d....
...w....
.dwwwd..
...w....
...c....
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
..d..d..
.c....c.
..bccb..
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
..wwd...
.wwdcd..
.ddcbba.
..cbaa..
........
........
""".split(), COLORS))
    return strip(frames, 8, 8)


UPDATE = (
    "v.t=v.particle_age;"
    "v.k=v.particle_random_4;"
    "v.wait=0.19*v.particle_random_3;"
    "v.u=Math.clamp((v.t-v.wait)/(v.particle_lifetime-v.wait),0,1);"
    "v.seed=360*v.particle_random_1;"
    "v.alt=Math.mod(17*v.particle_random_3,1);"
    "v.d=Math.sqrt(v.particle_random_2);"
    "v.limit=(v.radius??2.05);"
    "v.show=v.t>=v.wait;"
    ""
    "v.angle=v.seed+8*v.u;"
    "v.r=v.limit*v.d*(1-(1-v.u)*(1-v.u));"
    "v.high=0.09+4*v.u*(1-v.u)*(0.42+1.52*v.alt*Math.min(1,1.75*v.d));"
    "v.tile=v.u>0.94?3:(v.u>0.76?4:(v.k>0.82?0:(v.k>0.62?5:(v.k<0.2?2:1))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spring_splash",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/spring_splash"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 136
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.13*(0.72+0.28*v.particle_random_4)+0.19*v.particle_random_3"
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
