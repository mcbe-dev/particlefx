"""A crown of spray breaks into falling beads on a shallow landing."""
from pixels import rgb, sprite, strip

PREVIEW = {"every": 1.2, "width": 2.3, "height": 2.3, "floor": 0.045}
SECONDS = 3.6


ANGLE = "360 * variable.particle_random_1"
RADIUS = "(0.09 + variable.particle_age * (0.55 + variable.particle_random_3))"


def texture():
    colors = {"w": "ecffff", "l": "74e2ff", "b": "218adf"}
    foam = sprite(["......", "..ww..", ".wwll.", ".llbb.", "..bb.."], colors)
    jet = sprite(["..ww..", ".wwll.", "..llb.", "..lb..", "...b.."], colors)
    bead = sprite(["......", "..ww..", "..wl..", "..lb.."], colors)
    drop = sprite(["......", "..w...", "..ll..", "..lb..", "...b.."], colors)
    return strip([foam, jet, bead, bead, drop, bead, {(2, 2): rgb("ecffff"), (3, 2): rgb("74e2ff")}], 6, 6)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:water_skip",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/water_skip"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.1},
            "minecraft:emitter_rate_instant": {"num_particles": 34},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_initial_speed": 0,
            "minecraft:particle_lifetime_expression": {"max_lifetime": "0.35 + 0.4 * variable.particle_random_2"},
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    f"Math.cos({ANGLE}) * {RADIUS}",
                    "5 * variable.particle_age * (variable.particle_lifetime - variable.particle_age)",
                    f"Math.sin({ANGLE}) * {RADIUS}"]},
            "minecraft:particle_appearance_billboard": {
                "size": ["0.09 + 0.07 * variable.particle_random_4", "0.09 + 0.07 * variable.particle_random_4"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6, "texture_height": 42,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [6, 6], "step_UV": [0, 6],
                                 "max_frame": 7, "stretch_to_lifetime": True},
                },
            },
        },
    },
}
