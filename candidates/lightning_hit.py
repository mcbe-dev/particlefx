"""Yellow bolt that strikes the hit point twice and throws off crackling arcs: thunder swords, electric attacks."""
import math
import random

from PIL import Image

from pixels import grid, rgb, strip

PREVIEW = {"every": 1.3, "width": 3.2, "height": 3.2, "floor": 0.9, "body": True}
SECONDS = 2.6
WIDTH, HEIGHT, VARIANTS = 48, 64, 4
HIT = (24, 44)
WHITE, PALE, YELLOW, AMBER = rgb("ffffff"), rgb("fff48a"), rgb("ffd21e"), rgb("f08c10")


def zigzag(rng, top, lean):
    points, y = [(HIT[0] + lean * rng.uniform(1, 5), top)], top
    while HIT[1] - y > 13:
        x = points[-1][0] - lean * rng.uniform(8, 11)
        y += rng.uniform(11, 14)
        points += [(x, y), (x + lean * rng.uniform(9, 12), y - rng.uniform(1, 3))]
    return [*points, HIT]


def branch(rng, start, angle, reach):
    points, (x, y) = [start], start
    for step in range(3):
        turn = math.radians(angle + (38 if step % 2 else -38))
        x, y = x + math.cos(turn) * reach, y + math.sin(turn) * reach
        points.append((x, y))
    return points


def away(x, y, start, end):
    dx, dy = end[0] - start[0], end[1] - start[1]
    along = max(0, min(1, ((x - start[0]) * dx + (y - start[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(x - start[0] - along * dx, y - start[1] - along * dy)


def stroke(frame, points, thick, core, edge):
    for x, y in grid(WIDTH, HEIGHT):
        near = min(away(x, y, a, b) for a, b in zip(points, points[1:]))
        if near <= thick * 0.5:
            frame[x, y] = core
        elif near <= thick:
            frame.setdefault((x, y), edge)


def star(frame, reach):
    for x, y in grid(WIDTH, HEIGHT):
        dx, dy = abs(x - HIT[0]), abs(y - HIT[1])
        if dx + dy <= reach * 0.45 or min(dx, dy) == 0 and max(dx, dy) <= reach:
            frame[x, y] = WHITE
        elif dx + dy <= reach * 0.7:
            frame.setdefault((x, y), PALE)


def arcs(frame, rng, count, distance, reach, core, edge):
    turn = rng.uniform(0, 360)
    for index in range(count):
        angle = turn + index * 360 / count + rng.uniform(-20, 20)
        start = (HIT[0] + math.cos(math.radians(angle)) * distance, HIT[1] + math.sin(math.radians(angle)) * distance)
        stroke(frame, branch(rng, start, angle, reach), 0.75, core, edge)


def strike(rng, lean):
    first, second = zigzag(rng, 1, lean), zigzag(rng, 6, -lean)
    fork, other = branch(rng, first[2], 90 - lean * 55, 5), branch(rng, second[2], 90 + lean * 55, 5)
    frames = [{} for _ in range(10)]
    stroke(frames[0], first, 2.4, WHITE, YELLOW)
    star(frames[0], 9)
    stroke(frames[1], first, 2, WHITE, YELLOW)
    stroke(frames[1], fork, 1, PALE, YELLOW)
    star(frames[1], 6)
    arcs(frames[1], rng, 3, 5, 4, PALE, YELLOW)
    stroke(frames[2], first, 1.3, YELLOW, AMBER)
    arcs(frames[2], rng, 4, 4, 5.5, WHITE, YELLOW)
    arcs(frames[3], rng, 3, 7, 5, YELLOW, AMBER)
    stroke(frames[4], second, 2, WHITE, YELLOW)
    stroke(frames[4], other, 1, PALE, YELLOW)
    star(frames[4], 7)
    stroke(frames[5], second, 1.3, YELLOW, AMBER)
    arcs(frames[5], rng, 4, 4, 5.5, WHITE, YELLOW)
    arcs(frames[6], rng, 3, 8, 5, PALE, YELLOW)
    arcs(frames[7], rng, 3, 10, 3, YELLOW, AMBER)
    arcs(frames[8], rng, 2, 11, 2.5, YELLOW, AMBER)
    arcs(frames[9], rng, 2, 14, 1.2, AMBER, AMBER)
    return strip(frames, WIDTH, HEIGHT)


def texture():
    image = Image.new("RGBA", (WIDTH * VARIANTS, HEIGHT * 10))
    for index in range(VARIANTS):
        image.paste(strike(random.Random(index), 1 if index % 2 else -1), (index * WIDTH, 0))
    return image


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lightning_hit",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/lightning_hit"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {},
            "minecraft:emitter_rate_instant": {"num_particles": 1},
            "minecraft:emitter_shape_point": {"offset": [0, 0.4, 0]},
            "minecraft:particle_initial_speed": 0,
            "minecraft:particle_lifetime_expression": {"max_lifetime": 0.5},
            "minecraft:particle_appearance_billboard": {
                "size": [0.8, 1.067],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": WIDTH * VARIANTS, "texture_height": HEIGHT * 10,
                    "flipbook": {"base_UV": [f"Math.floor(variable.particle_random_1 * {VARIANTS}) * {WIDTH}", 0],
                                 "size_UV": [WIDTH, HEIGHT], "step_UV": [0, HEIGHT],
                                 "max_frame": 10, "stretch_to_lifetime": True},
                },
            },
        },
    },
}
