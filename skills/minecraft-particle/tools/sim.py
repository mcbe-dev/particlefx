"""Particle simulation and drawing. Semantics follow JannisX11/wintersky (MIT), the engine behind Snowstorm."""
import math
import random
from dataclasses import dataclass, field

from PIL import Image, ImageChops

from molang import Env, MolangError, evaluate

TICK = 1 / 30
BODY = [(-0.225, 1.35, 0.45, 0.45, "#a9a3ad"), (-0.225, 0.675, 0.45, 0.675, "#8b8590"),
        (-0.45, 0.675, 0.225, 0.675, "#99939e"), (0.225, 0.675, 0.225, 0.675, "#7b7580"),
        (-0.225, 0, 0.225, 0.675, "#77717c"), (0, 0, 0.225, 0.675, "#68626d")]
SUPPORTED = {
    "emitter_initialization", "emitter_lifetime_once", "emitter_lifetime_looping", "emitter_lifetime_expression",
    "emitter_rate_instant", "emitter_rate_steady", "emitter_rate_manual", "emitter_shape_point", "emitter_shape_sphere",
    "emitter_shape_box", "emitter_shape_disc", "emitter_shape_custom", "emitter_shape_entity_aabb", "emitter_local_space",
    "particle_initialization", "particle_initial_speed", "particle_initial_spin", "particle_lifetime_expression",
    "particle_motion_dynamic", "particle_motion_parametric", "particle_motion_collision", "particle_appearance_billboard",
    "particle_appearance_tinting", "particle_appearance_lighting",
}


def curve(spec):
    nodes = spec["nodes"]
    if spec["type"] not in ("linear", "bezier", "catmull_rom"):
        raise MolangError(f"curve type {spec['type']!r} is not supported by the preview")

    def value(env):
        span = evaluate(spec.get("horizontal_range", 1), env) or 1
        t = max(0.0, min(1.0, evaluate(spec["input"], env) / span))
        points = [evaluate(node, env) for node in nodes]
        if spec["type"] == "bezier":
            a, b, c, d = points
            return a * (1 - t) ** 3 + 3 * b * t * (1 - t) ** 2 + 3 * c * t * t * (1 - t) + d * t**3
        if spec["type"] == "catmull_rom":
            position = t * (len(points) - 3)
            index = min(int(position), len(points) - 4)
            f = position - index
            a, b, c, d = points[index:index + 4]
            return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f**3)
        position = t * (len(points) - 1)
        index = min(int(position), len(points) - 2)
        return points[index] + (points[index + 1] - points[index]) * (position - index)

    return value


@dataclass
class Emitter:
    env: Env
    carried: float = 0.0


@dataclass(eq=False)
class Particle:
    env: Env
    lifetime: float
    position: list
    velocity: list
    rotation: float
    spin: float
    age: float = 0.0
    frame: int = 0
    size: tuple = (0.0, 0.0)
    color: tuple = (1.0, 1.0, 1.0, 1.0)
    rect: tuple = (0, 0, 1, 1)


@dataclass
class Preview:
    """How a host would trigger the particle: `burst` emitters every `every` seconds, with `variables` set on each.

    `floor` is how far the emitter is above the ground. `body` stands a player at the emitter.
    `front` moves a hit onto the model's surface. Keep other emitters at their authored origin.
    Use `focus_z` to frame a long trail in exterior views. The first-person eye stays on the player."""

    every: float = 0.0
    burst: int = 1
    variables: dict = field(default_factory=dict)
    width: float = 2.0
    height: float = 2.0
    floor: float = 0.4
    body: bool = False
    front: float = 0.0
    focus_z: float = 0.0  # Centre exterior views without moving the emitter or first-person eye.


class Scene:
    def __init__(self, particle_file, preview, seed=1):
        effect = particle_file["particle_effect"]
        self.components = {key.removeprefix("minecraft:"): value for key, value in effect["components"].items()}
        self.curves = {f"variable.{key.partition('.')[2].lower()}": curve(spec)
                       for key, spec in effect.get("curves", {}).items()}
        self.preview, self.rng, self.time = preview, random.Random(seed), 0.0
        self.particles, self.emitters, self.next_burst, self.born = [], [], 0.0, []

    def get(self, name, default=None):
        return self.components.get(name, default if default is not None else {})

    def value(self, expression, env):
        return evaluate(expression, env)

    def vector(self, expressions, env):
        return [evaluate(expression, env) for expression in expressions]

    def start_emitter(self):
        env = Env(self.rng, curves=self.curves)
        for index in range(1, 5):
            env.values[f"variable.emitter_random_{index}"] = self.rng.random()
        env.values["variable.emitter_age"] = 0.0
        for name, value in self.preview.variables.items():
            env.values[f"variable.{name}"] = self.value(value, env)
        creation = self.get("emitter_initialization").get("creation_expression")
        if creation:
            self.value(creation, env)
        self.emitters.append(Emitter(env))
        self.emit_instant(env)
        if "emitter_rate_manual" in self.components:
            self.spawn(env)

    def shape(self, env):
        name = next((key for key in self.components if key.startswith("emitter_shape_")), None)
        spec = self.get(name) if name else {}
        rng, position, surface = self.rng, [0.0, 0.0, 0.0], spec.get("surface_only", False)
        if name == "emitter_shape_sphere":
            radius = self.value(spec.get("radius", 1), env) * (1 if surface else rng.random() ** (1 / 3))
            position = [axis * radius for axis in self.random_direction()]
        elif name in ("emitter_shape_box", "emitter_shape_entity_aabb"):
            half = self.vector(spec.get("half_dimensions", [0.5, 1, 0.5]), env)
            position = [rng.uniform(-h, h) for h in half]
            if surface:
                axis = rng.randrange(3)
                position[axis] = half[axis] * rng.choice((-1, 1))
        elif name == "emitter_shape_disc":
            radius = self.value(spec.get("radius", 1), env) * (1 if surface else math.sqrt(rng.random()))
            angle = rng.uniform(0, math.tau)
            position = [radius * math.cos(angle), 0.0, radius * math.sin(angle)]
        direction = spec.get("direction", "outwards")
        if isinstance(direction, str):
            length = math.hypot(*position)
            heading = [axis / length for axis in position] if length > 1e-9 else self.random_direction()
            if direction == "inwards":
                heading = [-axis for axis in heading]
        else:
            heading = self.vector(direction, env)
            length = math.hypot(*heading)
            heading = [axis / length for axis in heading] if length > 1e-9 else [0.0, 0.0, 0.0]
        offset = self.vector(spec.get("offset", [0, 0, 0]), env)
        return [p + o for p, o in zip(position, offset)], heading

    def random_direction(self):
        z, angle = self.rng.uniform(-1, 1), self.rng.uniform(0, math.tau)
        ring = math.sqrt(1 - z * z)
        return [ring * math.cos(angle), z, ring * math.sin(angle)]

    def spawn(self, emitter):
        env = Env(self.rng, parent=emitter, curves=self.curves)
        for index in range(1, 5):
            env.values[f"variable.particle_random_{index}"] = self.rng.random()
        env.values["variable.particle_age"] = 0.0
        lifetime = self.value(self.get("particle_lifetime_expression").get("max_lifetime", 1), env)
        env.values["variable.particle_lifetime"] = lifetime
        setup = self.get("particle_initialization").get("per_update_expression")
        if setup:
            self.value(setup, env)
        position, heading = self.shape(env)
        speed = self.components.get("particle_initial_speed", 0)
        if isinstance(speed, list):
            velocity = self.vector(speed, env)
        else:
            speed = self.value(speed, env)
            velocity = [axis * speed for axis in heading]
        spin = self.get("particle_initial_spin")
        particle = Particle(env, lifetime, position, velocity,
                            self.value(spin.get("rotation", 0), env), self.value(spin.get("rotation_rate", 0), env))
        self.look(particle)
        self.particles.append(particle)
        self.born.append(particle)

    def step(self):
        while self.time + 1e-9 >= self.next_burst:
            for _ in range(self.preview.burst):
                self.start_emitter()
            self.next_burst = self.next_burst + self.preview.every if self.preview.every else math.inf
        self.emitters = [emitter for emitter in self.emitters if self.run_emitter(emitter)]
        self.particles = [particle for particle in self.particles if self.move(particle)]
        self.time += TICK

    def run_emitter(self, emitter):
        env = emitter.env
        env.values["variable.emitter_age"] += TICK
        update = self.get("emitter_initialization").get("per_update_expression")
        if update:
            self.value(update, env)
        age, once = env.values["variable.emitter_age"], self.components.get("emitter_lifetime_once")
        looping, expression = self.get("emitter_lifetime_looping"), self.get("emitter_lifetime_expression")
        if once is not None and age > self.value(once.get("active_time", 10), env):
            return False
        if self.value(expression.get("expiration_expression", 0), env):
            return False
        if "emitter_lifetime_looping" in self.components:
            active = self.value(looping.get("active_time", 10), env)
            if age > active + self.value(looping.get("sleep_time", 0), env):
                env.values["variable.emitter_age"] = age = 0.0
                self.emit_instant(env)
            if age > active:
                return True
        if not self.value(expression.get("activation_expression", 1), env):
            return True
        if "emitter_rate_steady" in self.components:
            self.emit_steady(emitter)
        return True

    def emit_instant(self, env):
        if "emitter_rate_instant" in self.components:
            for _ in range(int(self.value(self.get("emitter_rate_instant").get("num_particles", 10), env))):
                self.spawn(env)

    def emit_steady(self, emitter):
        rate = self.get("emitter_rate_steady")
        emitter.carried += self.value(rate.get("spawn_rate", 1), emitter.env) * TICK
        limit = self.value(rate.get("max_particles", 50), emitter.env)
        while emitter.carried >= 1:
            emitter.carried -= 1
            if len(self.particles) < limit:
                self.spawn(emitter.env)

    def move(self, particle):
        env = particle.env
        particle.age += TICK
        env.values["variable.particle_age"] = particle.age
        if particle.age > particle.lifetime:
            return False
        update = self.get("particle_initialization").get("per_update_expression")
        if update:
            self.value(update, env)
        expiration = self.get("particle_lifetime_expression").get("expiration_expression")
        if expiration and self.value(expiration, env):
            return False
        dynamic, parametric = self.get("particle_motion_dynamic"), self.get("particle_motion_parametric")
        if "relative_position" in parametric:
            particle.position = self.vector(parametric["relative_position"], env)
        else:
            drag = self.value(dynamic.get("linear_drag_coefficient", 0), env)
            push = self.vector(dynamic.get("linear_acceleration", [0, 0, 0]), env)
            particle.velocity = [v + (a - drag * v) * TICK for v, a in zip(particle.velocity, push)]
            particle.position = [p + v * TICK for p, v in zip(particle.position, particle.velocity)]
        if "rotation" in parametric:
            particle.rotation = self.value(parametric["rotation"], env)
        else:
            drag = self.value(dynamic.get("rotation_drag_coefficient", 0), env)
            particle.spin += (self.value(dynamic.get("rotation_acceleration", 0), env) - drag * particle.spin) * TICK
            particle.rotation += particle.spin * TICK
        if not self.collide(particle):
            return False
        self.look(particle)
        return True

    def collide(self, particle):
        spec = self.components.get("particle_motion_collision")
        floor = -self.preview.floor
        if spec is None or not self.value(spec.get("enabled", 1), particle.env):
            return True
        radius = max(spec.get("collision_radius", 0), 1e-4)
        if particle.position[1] - radius > floor:
            return True
        if spec.get("expire_on_contact"):
            return False
        particle.position[1] = floor + radius
        slow = self.value(spec.get("collision_drag", 0), particle.env) * TICK
        x, y, z = particle.velocity
        particle.velocity = [math.copysign(max(abs(x) - slow, 0), x),
                             abs(y) * spec.get("coefficient_of_restitution", 0),
                             math.copysign(max(abs(z) - slow, 0), z)]
        return True

    def look(self, particle):
        env, billboard = particle.env, self.get("particle_appearance_billboard")
        render = self.get("particle_initialization").get("per_render_expression")
        if render:
            self.value(render, env)
        particle.size = tuple(max(0.0, axis) for axis in self.vector(billboard["size"], env))
        uv = billboard.get("uv", {})
        book = uv.get("flipbook")
        if book:
            count = max(1, int(self.value(book.get("max_frame", 1), env)))
            rate = count / particle.lifetime if book.get("stretch_to_lifetime") else book.get("frames_per_second", 8)
            frame = int(particle.age * rate + 1e-6)
            particle.frame = frame % count if book.get("loop") else min(frame, count - 1)
            u, v = self.vector(book["base_UV"], env)
            du, dv = book.get("step_UV", [0, 0])
            particle.rect = (u + du * particle.frame, v + dv * particle.frame, *book.get("size_UV", uv.get("uv_size", [1, 1])))
        else:
            particle.rect = (*self.vector(uv.get("uv", [0, 0]), env), *self.vector(uv.get("uv_size", [1, 1]), env))
        particle.color = self.tint(env)

    def tint(self, env):
        color = self.get("particle_appearance_tinting").get("color", [1, 1, 1, 1])
        if isinstance(color, dict):
            stops = color["gradient"]
            if isinstance(stops, list):
                stops = {index / max(1, len(stops) - 1): stop for index, stop in enumerate(stops)}
            stops = sorted((float(key), self.channels(stop, env)) for key, stop in stops.items())
            at = self.value(color.get("interpolant", 0), env)
            before = [stop for stop in stops if stop[0] <= at] or stops[:1]
            after = [stop for stop in stops if stop[0] > at] or before[-1:]
            (start, low), (end, high) = before[-1], after[0]
            mix = (at - start) / (end - start) if end > start else 0
            color = [a + (b - a) * mix for a, b in zip(low, high)]
        else:
            color = self.channels(color, env)
        return tuple(max(0.0, min(1.0, channel)) for channel in color)

    def channels(self, color, env):
        if isinstance(color, str):
            digits = color.lstrip("#")
            values = [int(digits[i:i + 2], 16) / 255 for i in range(0, len(digits), 2)]
            return values[1:] + values[:1] if len(values) == 4 else values + [1.0]
        values = self.vector(color, env)
        return values if len(values) == 4 else values + [1.0]


def crop(texture, particle_file, rect):
    uv = particle_file["particle_effect"]["components"]["minecraft:particle_appearance_billboard"].get("uv", {})
    sx = texture.width / uv.get("texture_width", 1)
    sy = texture.height / uv.get("texture_height", 1)
    u, v, w, h = rect
    return texture.crop((round(u * sx), round(v * sy), round((u + w) * sx), round((v + h) * sy)))


def shade(sprite, color, material):
    red, green, blue, alpha = sprite.split()
    red, green, blue = (channel.point(lambda x, m=m: int(x * m)) for channel, m in zip((red, green, blue), color))
    if material == "particles_alpha":
        alpha = alpha.point(lambda x: 255 if x >= 128 else 0)
    elif material == "particles_opaque":
        alpha = alpha.point(lambda x: 255)
    else:
        alpha = alpha.point(lambda x: int(x * color[3]))
    return Image.merge("RGBA", (red, green, blue, alpha))


def backdrop(preview, scale):
    width, height = round(preview.width * scale), round(preview.height * scale)
    image = Image.new("RGBA", (width, height), (104, 128, 152, 255))
    ground = height - round((preview.height * 0.2) * scale)
    image.paste((78, 98, 62, 255), (0, ground, width, height))
    image.paste((52, 60, 72, 255), (width // 2, 0, width, ground))
    image.paste((40, 48, 36, 255), (width // 2, ground, width, height))
    return image


def stand(image, ground, scale):
    for x, y, width, height, color in BODY:
        left, top = round(image.width / 2 + x * scale), round(ground - (y + height) * scale)
        image.paste(color, (left, top, left + math.ceil(width * scale), top + math.ceil(height * scale)))


def draw(scene, texture, particle_file, scale):
    preview = scene.preview
    material = particle_file["particle_effect"]["description"]["basic_render_parameters"]["material"]
    image = backdrop(preview, scale)
    ground = image.height - round(preview.height * 0.2 * scale)
    origin = image.width / 2, ground - preview.floor * scale
    behind = [particle for particle in scene.particles if particle.position[2] < 0]
    if preview.body and not behind:
        stand(image, ground, scale)
    for index, particle in enumerate(sorted(scene.particles, key=lambda p: p.position[2]), 1):
        width, height = (max(1, round(2 * axis * scale)) for axis in particle.size)
        sprite = shade(crop(texture, particle_file, particle.rect), particle.color, material)
        sprite = sprite.resize((width, height), Image.Resampling.NEAREST)
        if particle.rotation % 360:
            sprite = sprite.rotate(particle.rotation, Image.Resampling.NEAREST, expand=True)
        x = round(origin[0] + particle.position[0] * scale - sprite.width / 2)
        y = round(origin[1] - particle.position[1] * scale - sprite.height / 2)
        layer = Image.new("RGBA", image.size)
        layer.paste(sprite, (x, y))
        if material == "particles_add":
            light = Image.alpha_composite(Image.new("RGBA", image.size, (0, 0, 0, 255)), layer)
            image = ImageChops.add(image, light)
        else:
            image.alpha_composite(layer)
        if preview.body and index == len(behind):
            stand(image, ground, scale)
    return image


def play(particle_file, texture, preview, seconds, scale=64, every=2, seed=1):
    scene, frames = Scene(particle_file, preview, seed), []
    for tick in range(round(seconds / TICK)):
        scene.step()
        if tick % every == 0:
            frames.append(draw(scene, texture, particle_file, scale))
    return frames, scene
