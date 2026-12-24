"""Dense ink wells up in dark plumes, then breaks into sinking violet droplets."""
from pixels import sprite, strip

TAGS = ['cloud', 'magic']
PREVIEW = {'width': 5.9, 'height': 4.1, 'body': True, 'floor': 0, 'every': 2.82}
SECONDS = 5.64

COLORS = {'a': '15162b', 'b': '292640', 'c': '43365b', 'd': '746291', 'w': 'b299cc'}


def texture():
    frames = []
    frames.append(sprite("""
........
...dc...
..dccb..
.ccbbba.
.cbbaba.
..baaa..
...aa...
........
""".split(), COLORS))
    frames.append(sprite("""
........
...d....
..cccb..
.cbbba..
.bbaa...
..aa....
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...d....
..dcb...
..cba...
...a....
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...c....
...b....
...a....
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
...cb...
...aa...
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
...d....
........
........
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
    "v.limit=Math.max(0,v.radius??1.91);"
    "v.show=v.t>=v.wait;"
    "v.angle=v.seed+12*Math.sin(360*v.u+v.seed);"
    "v.r=v.limit*v.d*(1-Math.pow(1-v.u,8));"
    "v.height=(0.36+1.59*v.alt)*Math.min(1,v.d*1.65);"
    "v.high=0.15+v.height*(1-Math.pow(1-v.u,5))*(1-Math.pow(v.u,5));"
    "v.tile=v.u>0.84?(v.k>0.5?3:4):(v.k>0.93?5:(v.k>0.7?2:(v.alt<0.55?1:0)));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ink_veil",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ink_veil"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 148
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.18*(0.72+0.28*v.particle_random_4)+0.38*v.particle_random_3"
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
