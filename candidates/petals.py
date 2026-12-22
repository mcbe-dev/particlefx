"""Pink petals that spin slowly down and drift further sideways the longer they fall."""
from pixels import rgb, strip

REFERENCE = "minecraft:cherry_leaves_particle"
PREVIEW = {"every": 0.12, "width": 3.2, "height": 3.2, "floor": 2.0}
SECONDS = 4.0
SHAPES = [["ll.", "lad", ".ll"], [".ld", "lll", "al."], [".l.", "lld", "la."], ["dl.", "ll.", ".la"]]
TONES = [("f7b8dc", "ee9fcb"), ("e792c0", "dd7fb2"), ("dd70aa", "cf5c9a")]


def texture():
    frames = []
    for light, dark in TONES:
        for shape in SHAPES:
            colors = {"l": rgb(light), "a": rgb(light), "d": rgb(dark)}
            frames.append({(x, y): colors[key] for y, row in enumerate(shape) for x, key in enumerate(row) if key != "."})
    return strip(frames, 3, 3)


SIZE = "variable.particle_random_1 > 0.5 ? 0.05 : 0.075"
DRIFT = "2 * Math.pow(variable.particle_age / 15, 1.25)"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:petals",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/petals"},
        },
        "components": {
            "minecraft:emitter_lifetime_expression": {},
            "minecraft:emitter_rate_manual": {"max_particles": 500},
            "minecraft:emitter_shape_box": {"half_dimensions": [0.5, 0, 0.5], "offset": [0.5, -0.075, 0.5]},
            "minecraft:particle_initial_speed": 0,
            "minecraft:particle_initial_spin": {"rotation": "Math.random(0, 360)", "rotation_rate": "Math.random(-30, 30)"},
            "minecraft:particle_lifetime_expression": {"max_lifetime": 15},
            "minecraft:particle_motion_dynamic": {
                "linear_acceleration": [f"Math.cos(variable.particle_random_3 * 60) * {DRIFT}", -0.3,
                                        f"Math.sin(variable.particle_random_3 * 60) * {DRIFT}"],
                "rotation_acceleration": "variable.particle_random_4 > 0.5 ? -5 : 5"},
            "minecraft:particle_motion_collision": {"collision_radius": 0.075, "collision_drag": 10, "expire_on_contact": True},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {"texture_width": 3, "texture_height": 36,
                       "uv": [0, "Math.floor(variable.particle_random_2 * 12) * 3"], "uv_size": [3, 3]},
            },
            "minecraft:particle_appearance_lighting": {},
        },
    },
}
