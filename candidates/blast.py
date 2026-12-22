"""Explosion puff: a grey dot swells to a white disc, opens off-centre and thins into a crescent."""
from pixels import coverage, disc, grid, rgb, strip

REFERENCE = "minecraft:large_explosion"
PREVIEW = {"every": 0.12, "burst": 1, "width": 2.6, "height": 2.6, "floor": 1.05}
SECONDS = 2.4
FRAMES = 16


def texture():
    frames = []
    for index in range(FRAMES):
        grow = min(1, index / 7)
        radius = 1.0 + 1.9 * grow + 0.17 * max(0, index - 7)
        hole = 0.5 * max(0, index - 5)
        shift = 3.7 - 0.16 * max(0, index - 5)
        outer, inner = disc(4, 4, radius), disc(shift, shift, hole)
        frame = {}
        for x, y in grid(8, 8):
            solid = coverage(lambda px, py: outer(px, py) and not inner(px, py), x, y)
            if solid >= 0.5:
                edge = solid < 0.9 or index < 2
                frame[x, y] = rgb("d2d2d2" if edge else "ffffff")
        frames.append(frame)
    return strip(frames, 8, 8)


SHADE = "variable.particle_random_1 * 0.6 + 0.4"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:blast",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/blast"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {},
            "minecraft:emitter_rate_instant": {"num_particles": 1},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_initial_speed": 0,
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(0.3, 0.5)"},
            "minecraft:particle_appearance_billboard": {
                "size": [1, 1],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 128,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [8, 8], "step_UV": [0, 8],
                                 "max_frame": 16, "stretch_to_lifetime": True},
                },
            },
            "minecraft:particle_appearance_tinting": {"color": [SHADE, SHADE, SHADE, 1]},
        },
    },
}
