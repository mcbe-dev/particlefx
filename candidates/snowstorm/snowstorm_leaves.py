"""Green leaves that rock and turn as they fall: trees, forests. Sprite by JannisX11, from Snowstorm (CC0)."""
from snowstorm import CREDIT, load, particle

PREVIEW = {"every": 0, "width": 3.0, "height": 3.0, "floor": 2.0}
SECONDS = 5.0


def texture():
    return load("leaves")


SWAY = "variable.particle_age * 140 + variable.particle_random_2 * 360"
PARTICLE = particle("leaves", "0.11 + variable.particle_random_1 * 0.04", {
    "uv": ["Math.floor(variable.particle_random_3 * 2) * 8", "Math.floor(variable.particle_random_4 * 2) * 8"],
    "uv_size": [8, 8],
}, {
    "emitter_lifetime_looping": {"active_time": 1},
    "emitter_rate_steady": {"spawn_rate": 5, "max_particles": 40},
    "emitter_shape_box": {"half_dimensions": [1, 0.1, 1], "direction": [0, -1, 0]},
    "particle_initial_speed": 0.4,
    "particle_initial_spin": {"rotation": "Math.random(0, 360)", "rotation_rate": "Math.random(-70, 70)"},
    "particle_lifetime_expression": {"max_lifetime": 6},
    "particle_motion_dynamic": {
        "linear_acceleration": [f"Math.cos({SWAY}) * 1.6", -1, f"Math.sin({SWAY}) * 1.6"], "linear_drag_coefficient": 1.6},
    "particle_motion_collision": {"collision_radius": 0.05, "expire_on_contact": True},
    "particle_appearance_lighting": {},
})
