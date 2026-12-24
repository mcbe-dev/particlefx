"""A sand shock rolls along the ground and peels up in short, gritty gusts."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst', 'drift']
PREVIEW = {'width': 5.9, 'height': 4.1, 'body': True, 'floor': 0, 'every': 2.27}
SECONDS = 4.54

COLORS = {'a': '795037', 'b': 'a36c40', 'c': 'ca9154', 'd': 'eabb74', 'w': 'fbe1a1'}


def texture():
    frames = []
    frames.append(sprite("""
........
...wd...
..wdddc.
.ddcccb.
..ccbbb.
...bba..
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...dd...
..wdcc..
.dccbb..
.bbba...
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
...wc...
...db...
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
..dc....
..cba...
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
..wwdc..
...cb...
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
    "v.wait=0.26*v.particle_random_3;"
    "v.u=Math.clamp((v.t-v.wait)/(v.particle_lifetime-v.wait),0,1);"
    "v.seed=360*v.particle_random_1;"
    "v.alt=Math.mod(17*v.particle_random_3,1);"
    "v.d=Math.sqrt(v.particle_random_2);"
    "v.limit=Math.max(0,v.radius??2.25);"
    "v.show=v.t>=v.wait;"
    "v.angle=v.seed+(0.5+v.alt)*112*v.u;"
    "v.r=v.limit*(0.48+0.52*v.d)*(1-Math.pow(1-v.u,6));"
    "v.lift=Math.max(0,(v.u-0.28)/0.72);"
    "v.high=0.13+0.31*v.alt+0.15*Math.sin(360*v.u+v.seed)+v.lift*(0.24+1.38*v.k);"
    "v.tile=v.u>0.88?5:(v.k>0.68?(v.u>0.55?2:4):(v.u>0.69?3:(v.alt>0.45?0:1)));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dust_whorl",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dust_whorl"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 154
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.75*(0.72+0.28*v.particle_random_4)+0.26*v.particle_random_3"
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
                "rotation": "Math.round(1.5*Math.sin(v.seed+360*v.u))*22.5"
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
