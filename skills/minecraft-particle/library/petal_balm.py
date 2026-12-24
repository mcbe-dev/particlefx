"""Petals rise in a rosy cloud with scattered heart sparks above the healed area."""
from pixels import sprite, strip

TAGS = ['cloud', 'magic', 'drift']
PREVIEW = {'width': 5.9, 'height': 4.1, 'body': True, 'floor': 0, 'every': 2.46}
SECONDS = 4.92

COLORS = {'a': 'b52d5f', 'b': 'ea5075', 'c': 'ff8990', 'd': 'ffc2ac', 'w': 'fff5d4'}


def texture():
    frames = []
    frames.append(sprite("""
........
........
..c..c..
.dwwdcc.
.cbccba.
..bbba..
...ba...
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...dwc..
..dcdc..
..cbb...
..ba....
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...dd...
..dcc...
..ba....
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...d....
..dwd...
...d....
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
...cw...
...bc...
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
...d....
...w....
.dwwwd..
...w....
...d....
........
........
""".split(), COLORS))
    return strip(frames, 8, 8)


UPDATE = (
    "v.t=v.particle_age;"
    "v.k=v.particle_random_4;"
    "v.wait=0.38*v.particle_random_3;"
    "v.u=Math.clamp((v.t-v.wait)/(v.particle_lifetime-v.wait),0,1);"
    "v.seed=360*v.particle_random_1;"
    "v.alt=Math.mod(17*v.particle_random_3,1);"
    "v.d=Math.sqrt(v.particle_random_2);"
    "v.limit=(v.radius??1.85);"
    "v.show=v.t>=v.wait;"
    ""
    "v.angle=v.seed+42*v.u;"
    "v.r=v.limit*v.d*(1-Math.pow(1-v.u,5))*(1-0.12*v.u);"
    "v.high=0.13+v.u*(0.94+1.48*v.alt*Math.min(1,2*v.d))+0.12*Math.sin(v.seed+480*v.u);"
    "v.tile=v.u>0.86?4:(v.k>0.86?0:(v.k<0.25?(v.u>0.46&&v.u<0.69?5:3):(Math.sin(900*v.u+v.seed)>0?1:2)));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:petal_balm",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/petal_balm"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 114
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.82*(0.72+0.28*v.particle_random_4)+0.38*v.particle_random_3"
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
                "rotation": "v.k>0.86?0:Math.round(2*Math.sin(v.seed+480*v.u))*22.5"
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
