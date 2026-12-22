"""Blue balls that pop up and bounce on the ground. Sprite by JannisX11, from Snowstorm (CC0)."""
from snowstorm import CREDIT, load, particle

PREVIEW = {"every": 2.4, "width": 3.0, "height": 2.6, "floor": 0.2}
SECONDS = 4.8


def texture():
    return load("ball")


PARTICLE = particle("ball", "0.1 + variable.particle_random_1 * 0.06", {"uv": [0, 0], "uv_size": [16, 16]}, {
    "emitter_lifetime_once": {"active_time": 0.8},
    "emitter_rate_steady": {"spawn_rate": 8, "max_particles": 12},
    "emitter_shape_custom": {"direction": ["Math.random(-0.3, 0.3)", 1, "Math.random(-0.3, 0.3)"]},
    "particle_initial_speed": "Math.random(3.6, 5)",
    "particle_lifetime_expression": {"max_lifetime": "Math.random(1.6, 2.2)"},
    "particle_motion_dynamic": {"linear_acceleration": [0, -10, 0], "linear_drag_coefficient": 0.2},
    "particle_motion_collision": {"collision_radius": 0.12, "collision_drag": 0.2, "coefficient_of_restitution": 0.6},
})
