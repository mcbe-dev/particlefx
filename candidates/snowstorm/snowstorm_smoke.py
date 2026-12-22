"""White puffs that rise and break into crumbs: chimneys, steam. Sprite by JannisX11, from Snowstorm (CC0)."""
from snowstorm import CREDIT, load, particle

PREVIEW = {"every": 0, "width": 2.4, "height": 3.0, "floor": 0.2}
SECONDS = 4.0


def texture():
    return load("smoke")


PARTICLE = particle("smoke", "0.2 + variable.particle_random_1 * 0.1", {
    "flipbook": {"base_UV": [0, 0], "size_UV": [16, 16], "step_UV": [0, 16], "max_frame": 8, "stretch_to_lifetime": True},
}, {
    "emitter_lifetime_looping": {"active_time": 1},
    "emitter_rate_steady": {"spawn_rate": 4, "max_particles": 20},
    "emitter_shape_disc": {"radius": 0.15, "direction": ["Math.random(-0.2, 0.2)", 1, "Math.random(-0.2, 0.2)"]},
    "particle_initial_speed": "Math.random(0.7, 1)",
    "particle_lifetime_expression": {"max_lifetime": "Math.random(1.6, 2.2)"},
    "particle_motion_dynamic": {"linear_acceleration": [0, 0.3, 0], "linear_drag_coefficient": 0.3},
    "particle_appearance_lighting": {},
})
