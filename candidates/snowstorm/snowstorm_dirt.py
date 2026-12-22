"""Clods of earth thrown up from the ground that tumble back down: digging, impacts. Sprite by JannisX11, from Snowstorm (CC0)."""
from snowstorm import CREDIT, load, particle

PREVIEW = {"every": 2.0, "width": 3.0, "height": 2.4, "floor": 0.1}
SECONDS = 4.0


def texture():
    return load("dirt")


PARTICLE = particle("dirt", "0.16 + variable.particle_random_1 * 0.1", {"uv": [0, 0], "uv_size": [16, 16]}, {
    "emitter_lifetime_once": {"active_time": 0.3},
    "emitter_rate_steady": {"spawn_rate": 20, "max_particles": 10},
    "emitter_shape_disc": {"radius": 0.3, "direction": ["Math.random(-0.45, 0.45)", 1, "Math.random(-0.45, 0.45)"]},
    "particle_initial_speed": "Math.random(2.6, 4.4)",
    "particle_initial_spin": {"rotation": "Math.random(0, 360)", "rotation_rate": "Math.random(-240, 240)"},
    "particle_lifetime_expression": {"max_lifetime": 2},
    "particle_motion_dynamic": {"linear_acceleration": [0, -9, 0], "linear_drag_coefficient": 0.3},
    "particle_motion_collision": {"collision_radius": 0.05, "expire_on_contact": True},
    "particle_appearance_lighting": {},
})
