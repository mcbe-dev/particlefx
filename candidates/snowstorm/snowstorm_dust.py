"""Grey dust kicked outward along the ground: landings, footsteps. Sprite by JannisX11, from Snowstorm (CC0)."""
from snowstorm import CREDIT, load, particle

PREVIEW = {"every": 1.6, "width": 3.0, "height": 2.0, "floor": 0.1}
SECONDS = 4.8


def texture():
    return load("dust")


PARTICLE = particle("dust", "0.11 + variable.particle_random_1 * 0.08", {
    "flipbook": {"base_UV": [0, 0], "size_UV": [8, 8], "step_UV": [0, 8], "max_frame": 8, "stretch_to_lifetime": True},
}, {
    "emitter_lifetime_once": {"active_time": 1},
    "emitter_rate_instant": {"num_particles": 9},
    "emitter_shape_disc": {"radius": 0.3, "surface_only": True, "direction": "outwards"},
    "particle_initial_speed": "Math.random(1.4, 2.8)",
    "particle_initial_spin": {"rotation": "Math.random(0, 360)"},
    "particle_lifetime_expression": {"max_lifetime": "Math.random(0.6, 1.1)"},
    "particle_motion_dynamic": {"linear_acceleration": [0, 0.9, 0], "linear_drag_coefficient": 3},
    "particle_appearance_lighting": {},
})
