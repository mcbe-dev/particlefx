"""A flurry kicks up loose snow, hangs briefly, then drifts down across the whole area."""
from pixels import sprite, strip

TAGS = ['drift', 'cloud']
PREVIEW = {'width': 5.9, 'height': 4.1, 'body': True, 'floor': 0, 'every': 2.78}
SECONDS = 5.56

COLORS = {'a': '6395b9', 'b': '8ebedc', 'c': 'bce3f9', 'd': 'e3f6ff', 'w': 'ffffff'}


def texture():
    frames = []
    frames.append(sprite("""
...c....
.d.w.d..
..dwd...
.cwwwc..
..dwd...
.d.w.d..
...c....
........
""".split(), COLORS))
    frames.append(sprite("""
........
...w....
..dwd...
.wwwww..
..dwd...
...w....
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
...ww...
...dc...
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
..wd....
..dcb...
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...ww...
..wwdd..
...dcb..
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
...w....
........
........
........
........
""".split(), COLORS))
    return strip(frames, 8, 8)


UPDATE = (
    "v.t=v.particle_age;"
    "v.k=v.particle_random_4;"
    "v.wait=0.28*v.particle_random_3;"
    "v.u=Math.clamp((v.t-v.wait)/(v.particle_lifetime-v.wait),0,1);"
    "v.seed=360*v.particle_random_1;"
    "v.alt=Math.mod(17*v.particle_random_3,1);"
    "v.d=Math.sqrt(v.particle_random_2);"
    "v.limit=Math.max(0,v.radius??2.18);"
    "v.show=v.t>=v.wait;"
    "v.angle=v.seed+54*v.u+6*Math.sin(600*v.u+v.seed);"
    "v.r=v.limit*v.d*(1-Math.pow(1-v.u,8));"
    "v.lift=Math.min(1,v.u*3.6);"
    "v.fall=Math.max(0,(v.u-0.28)/0.72);"
    "v.high=0.075+(0.91+1.46*v.alt*Math.min(1,1.92*v.d))*(1-(1-v.lift)*(1-v.lift))*(1-v.fall)+0.08*Math.sin(v.u*860+v.seed)*Math.sin(180*v.u);"
    "v.tile=v.u>0.93?5:(v.u<0.19?4:(v.k>0.89?0:(v.k>0.72?1:(v.k>0.45?3:2))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:powder_flurry",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/powder_flurry"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 146
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.24*(0.72+0.28*v.particle_random_4)+0.28*v.particle_random_3"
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
                "rotation": "v.k>0.72?45*Math.floor(5*v.u):0"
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
