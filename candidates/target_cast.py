"""An arcing shot aimed at the position sampled on release."""
from PIL import Image

TECHNIQUE = "snapshot"
TAGS = ["magic", "projectile"]
PREVIEW = {"width": 6, "height": 3.6, "floor": 1.25, "every": 1.6, "variables": {"dx": 0.25, "seconds": 1}}
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:target_cast",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/target_cast"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "(v.seconds??.65)+.18"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    0.168,
                    0.168
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 5,
                    "texture_height": 5,
                    "uv": [
                        0,
                        0
                    ],
                    "uv_size": [
                        5,
                        5
                    ]
                }
            },
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    "(v.dx??0)*Math.clamp(v.particle_age/(v.seconds??.65),0,1)",
                    "(v.dy??0)*Math.clamp(v.particle_age/(v.seconds??.65),0,1)+4*(v.lift??0)*Math.clamp(v.particle_age/(v.seconds??.65),0,1)*(1-Math.clamp(v.particle_age/(v.seconds??.65),0,1))",
                    "(v.dz??0)*Math.clamp(v.particle_age/(v.seconds??.65),0,1)"
                ]
            }
        }
    }
}


def texture():
    image = Image.new("RGBA", (5, 5))
    for x in range(5):
        for y in range(5):
            radius = abs(x - 2) + abs(y - 2)
            if radius < 3:
                color = "2dcaba" if radius == 2 else "b3ffed"
                image.putpixel((x, y), tuple(bytes.fromhex(color)) + (255,))
    return image
