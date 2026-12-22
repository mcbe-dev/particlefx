"""Builder for status effect particles: small sprites that live around a body 0.6 blocks wide and 1.8 tall."""
from pixels import sprite, strip

PREVIEW = {"every": 2.2, "width": 2.2, "height": 2.6, "floor": 0.05, "body": True}
SECONDS = 4.4
SPOT = ["(variable.particle_random_2 - 0.5) * 1.2", "0.2 + variable.particle_random_3 * 1.4",
        "(variable.particle_random_4 - 0.5) * 1.2"]


def film(text):
    lines = [line.split() for line in text.strip().splitlines()]
    for number, line in enumerate(lines, 1):
        if [len(row) for row in line] != [len(lines[0][0])] * len(lines[0]):
            raise ValueError(f"film row {number} does not match the size of the first row: {' '.join(line)}")
    return [list(rows) for rows in zip(*lines)]


def bloom(text):
    full = film(text)[0]
    width, height = len(full[0]), len(full)
    small = [["."] * width for _ in full]
    for y in range(height // 2 + 1):
        for x in range(width // 2 + 1):
            row, column = min(height - 1, 2 * y), min(width - 1, 2 * x)
            small[y + height // 4][x + width // 4] = full[row][column]
    faded = [[key if (x + 2 * y) % 3 == 0 else "." for x, key in enumerate(row)] for y, row in enumerate(full)]
    return [["".join(row) for row in small], full, full, full, ["".join(row) for row in faded]]


def paint(frames, palette):
    return strip([sprite(rows, palette) for rows in frames], len(frames[0][0]), len(frames[0]))


def drift(direction, speed, acceleration=(0, 0, 0), drag=0, half=(0.6, 0.7, 0.6), center=0.9, spin=None):
    motion = {
        "minecraft:emitter_shape_box": {
            "half_dimensions": list(half), "offset": [0, center, 0],
            "direction": direction if isinstance(direction, str) else list(direction)},
        "minecraft:particle_initial_speed": speed,
        "minecraft:particle_motion_dynamic": {
            "linear_acceleration": list(acceleration), "linear_drag_coefficient": drag},
    }
    if spin:
        motion["minecraft:particle_initial_spin"] = {"rotation": spin[0], "rotation_rate": spin[1]}
    return motion


def hover(rise=0, sway=0, rotation=0):
    x, y, z = SPOT
    return {
        "minecraft:emitter_shape_point": {},
        "minecraft:particle_motion_parametric": {
            "relative_position": [f"{x} + Math.sin(variable.particle_age * 300) * {sway}",
                                  f"{y} + variable.particle_age * {rise}", z],
            "rotation": rotation},
    }


def orbit(radius, turn, rise=0, low=0.2, high=1.6):
    angle = f"(variable.particle_random_2 * 360 + variable.particle_age * {turn})"
    return {
        "minecraft:emitter_shape_point": {},
        "minecraft:particle_motion_parametric": {
            "relative_position": [f"Math.cos({angle}) * {radius}",
                                  f"{low} + variable.particle_random_3 * {high - low} + variable.particle_age * {rise}",
                                  f"Math.sin({angle}) * {radius}"]},
    }


def simple(name, frames, motion=None, lifetime="Math.random(0.9, 1.3)", rate=6):
    motion = motion or drift([0, 1, 0], "Math.random(0.25, 0.5)", center=0.8)
    return effect(name, frames, motion, size=round(len(frames[0][0]) / 56, 3), lifetime=lifetime, rate=rate)


def effect(name, frames, motion, size=0.15, lifetime="Math.random(1, 1.4)", rate=6, active=1.2, burst=None, lit=False):
    width, height = len(frames[0][0]), len(frames[0])
    scale = "(0.85 + variable.particle_random_1 * 0.3)"
    components = {
        "minecraft:emitter_lifetime_once": {"active_time": active},
        **({"minecraft:emitter_rate_instant": {"num_particles": burst}} if burst else
           {"minecraft:emitter_rate_steady": {"spawn_rate": rate, "max_particles": 40}}),
        **motion,
        "minecraft:particle_lifetime_expression": {"max_lifetime": lifetime},
        "minecraft:particle_appearance_billboard": {
            "size": [f"{size} * {scale}", f"{size * height / width} * {scale}"],
            "facing_camera_mode": "lookat_xyz",
            "uv": {
                "texture_width": width, "texture_height": height * len(frames),
                "flipbook": {"base_UV": [0, 0], "size_UV": [width, height], "step_UV": [0, height],
                             "max_frame": len(frames), "stretch_to_lifetime": True},
            },
        },
    }
    if lit:
        components["minecraft:particle_appearance_lighting"] = {}
    return {
        "format_version": "1.10.0",
        "particle_effect": {
            "description": {
                "identifier": f"mcfx:{name}",
                "basic_render_parameters": {"material": "particles_alpha", "texture": f"textures/particle/mcfx/{name}"},
            },
            "components": components,
        },
    }
