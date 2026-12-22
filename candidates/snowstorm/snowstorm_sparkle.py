"""Gold stars that spin as they float up and shrink: treasure, pickups. Sprite by JannisX11, from Snowstorm (CC0)."""
from snowstorm import CREDIT, load, particle

PREVIEW = {"every": 2.4, "width": 2.4, "height": 2.4, "floor": 0.5}
SECONDS = 4.8


def texture():
    return load("sparkle")


LEFT = "1 - variable.particle_age / variable.particle_lifetime"
PARTICLE = particle("sparkle", f"(0.18 + variable.particle_random_1 * 0.1) * Math.min(1, 2 * ({LEFT}))", {
    "flipbook": {"base_UV": [0, 0], "size_UV": [16, 16], "step_UV": [0, 16], "frames_per_second": 10, "max_frame": 4, "loop": True},
}, {
    "emitter_lifetime_once": {"active_time": 1.6},
    "emitter_rate_steady": {"spawn_rate": 6, "max_particles": 20},
    "emitter_shape_box": {"half_dimensions": [0.6, 0.3, 0.6], "direction": [0, 1, 0]},
    "particle_initial_speed": "Math.random(0.3, 0.7)",
    "particle_lifetime_expression": {"max_lifetime": "Math.random(0.9, 1.4)"},
    "particle_motion_dynamic": {},
})
