"""Pink runes and rings that circle upward and dissolve: spells, enchanting. Sprite by JannisX11, from Snowstorm (CC0)."""
from snowstorm import CREDIT, load, particle

PREVIEW = {"every": 2.6, "width": 2.6, "height": 2.6, "floor": 0.2}
SECONDS = 5.2


def texture():
    return load("magic")


ANGLE = "variable.particle_random_1 * 360 + variable.particle_age * 130"
RADIUS = "(0.45 + variable.particle_random_2 * 0.35)"
PARTICLE = particle("magic", 0.14, {
    "flipbook": {
        "base_UV": ["Math.floor(variable.particle_random_3 * 2) * 8", "Math.floor(variable.particle_random_4 * 2) * 8"],
        "size_UV": [8, 8], "step_UV": [0, 16], "max_frame": 8, "stretch_to_lifetime": True},
}, {
    "emitter_lifetime_once": {"active_time": 1.6},
    "emitter_rate_steady": {"spawn_rate": 14, "max_particles": 40},
    "emitter_shape_point": {},
    "particle_lifetime_expression": {"max_lifetime": "Math.random(1, 1.6)"},
    "particle_motion_parametric": {"relative_position": [
        f"Math.cos({ANGLE}) * {RADIUS}", "variable.particle_random_2 * 0.5 + variable.particle_age * 0.8",
        f"Math.sin({ANGLE}) * {RADIUS}"]},
})
