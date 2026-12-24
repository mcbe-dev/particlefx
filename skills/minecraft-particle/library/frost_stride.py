"""A frost path forms step by step, holds as a whole, then cracks across all steps."""
from pixels import sprite, strip

TECHNIQUE = "tracks"
TAGS = ['trail', 'structure']
PREVIEW = {'width': 7.5, 'height': 4, 'every': 3.35, 'body': True, 'floor': 0, 'focus_z': 2.55}
SECONDS = 6.7

ICE = dict(a="2c5386", b="488cca", c="6bbbea", d="94e8ff", w="ebffff")


def texture():
    slab = sprite("""
..dwddddcddddccddwwd..
.wdcccddccbbccdddddcd.
wdccbddccbbccdddccbcdd
dcbcddccbdcdddcccbbccd
bcddwccbcdwdccbbcbdwcb
.bddbccdddcbbcccdddcb.
..abbbccccbbbbbccbaa..
""".split(), ICE)
    frames = []
    for radius in (3, 6, 9, 14):
        frames.append({(x,y):c for (x,y),c in slab.items()
                       if abs(x-10.5)+(x+3*y)%4 < radius})
    for shift in (0, 5, 9):
        for stage in range(4):
            frame = {}
            for (x,y),color in slab.items():
                seam = (x+shift+(0,1,1,2,1,0,0)[y])%7
                if stage == 0:
                    frame[x,y] = color
                    if seam == 0:
                        frame[x,y] = slab[3,0]
                elif seam >= stage and (x*3+y*5+shift)%11 > stage*3-3:
                    frame[x,y] = color
            frames.append(frame)
    return strip(frames, 22, 7)


UPDATE = (
    "v.h=v.bearing??(90+(v.yaw??0));"
    "v.i=Math.clamp(Math.round(((v.duration??3)-v.particle_lifetime)*((v.linked??0)?4:6.666667))-1,0,v.steps??12);"
    "v.z=(v.linked??0)?v.distance*v.i/v.steps:0.18+v.i*0.43;"
    "v.y=0.04+(v.dy??0)*v.i/(v.steps??12);"
    "v.left=v.particle_lifetime-v.particle_age;"
    "v.crack=0.38+0.08*v.particle_random_1-v.left;"
    "v.tile=v.crack<0?Math.min(3,Math.floor(v.particle_age*22)):4+4*Math.mod(v.i,3)+Math.min(3,Math.floor(10*v.crack));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:frost_stride",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/frost_stride"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": "(v.linked??0)?v.steps*0.25+0.30:2.01"
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": "(v.linked??0)?4:6.666667",
                "max_particles": 40
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "(v.duration??3)-v.emitter_age"
            },
            "minecraft:particle_initialization": {
                "per_update_expression": UPDATE
            },
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    "v.z*Math.cos(v.h)",
                    "v.y",
                    "v.z*Math.sin(v.h)"
                ],
                "rotation": "90-v.h"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    0.6875,
                    0.21875
                ],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                },
                "uv": {
                    "texture_width": 22,
                    "texture_height": 112,
                    "uv": [
                        0,
                        "7*(v.tile)"
                    ],
                    "uv_size": [
                        22,
                        7
                    ]
                }
            }
        }
    }
}
