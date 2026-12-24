"""A hot flash rolls out into pockets of smoke while sparks lift through the ash."""
from pixels import sprite, strip

TAGS = ['burst', 'cloud', 'drift']
PREVIEW = {'width': 5.9, 'height': 4.1, 'body': True, 'floor': 0, 'every': 2.15}
SECONDS = 4.3

COLORS = dict(a="494353", s="675d69", b="908187", h="bcaaa1",
              c="a94731", e="e4662d", d="ffa53f", w="fff0ae")


def texture():
    frames = []
    frames.append(sprite("""
........
...hb...
..hhbs..
.hbbssa.
.bssasa.
..saaa..
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
..hbb...
.hbssa..
..ssa...
...a....
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...cd...
..dwwc..
.eddec..
..cec...
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...w....
..dwd...
...c....
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
........
...bs...
...sa...
........
........
........
""".split(), COLORS))
    frames.append(sprite("""
........
........
...w....
...d....
...c....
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
    "v.limit=(v.radius??1.98);"
    "v.show=v.t>=v.wait;"
    ""
    "v.angle=v.seed+v.u*12;"
    "v.r=v.limit*v.d*(1-Math.pow(1-v.u,7))*(1-0.13*v.u);"
    "v.high=0.16+(v.k>0.69?(1.09+v.alt*Math.min(1,1.9*v.d))*v.u:0.93*v.u+0.52*v.alt)+0.1*Math.sin(v.seed+460*v.u);"
    "v.tile=v.k>0.69?(v.u<0.35?3:5):(v.u<0.12+0.16*v.particle_random_3?2:(v.u>0.73?4:(v.k<0.32?0:1)));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cinder_bloom",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cinder_bloom"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 142
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.65*(0.72+0.28*v.particle_random_4)+0.24*v.particle_random_3"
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
