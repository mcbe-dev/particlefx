"""Check that the browser engine and the Python preview agree on every recipe: `python web/parity.py`. Needs Node."""
import json
import subprocess
import sys
from dataclasses import asdict

from build import WEB, recipes
from sim import Scene

STEPS = 60
SCRIPT = """
const Engine = require(process.argv[1]);
const cases = JSON.parse(require("fs").readFileSync(0, "utf8"));
console.log(JSON.stringify(cases.map(({ particle, preview, steps }) => {
  const scene = new Engine.Scene(particle, preview, () => 0.4), seen = [];
  for (let i = 0; i < steps; i++) {
    scene.step();
    seen.push(scene.particles.map((p) => [...p.position, ...p.size, p.rotation, ...p.rect, ...p.color, ...(p.normal || [])]));
  }
  return seen;
})));
"""


class Fixed:
    def random(self):
        return 0.4

    def uniform(self, low, high):
        return low + (high - low) * 0.4

    def randrange(self, count):
        return int(0.4 * count)

    def randint(self, low, high):
        return low + int(0.4 * (high - low + 1))

    def choice(self, options):
        return options[int(0.4 * len(options))]


def python_run(recipe):
    # Use the authored expressions as the reference for the compiled browser JSON.
    scene, seen = Scene(recipe.module.PARTICLE, recipe.preview), []
    billboard = scene.get("particle_appearance_billboard")

    def normal(particle):
        direction = billboard.get("direction", {})
        if billboard.get("facing_camera_mode") != "direction_z" or direction.get("mode") != "custom":
            return []
        x, y, z = scene.vector(direction["custom_direction"], particle.env)
        if x == z == 0:
            return [x, -y, z] if y else []
        return [x, y, z]

    scene.rng = Fixed()
    for _ in range(STEPS):
        scene.step()
        seen.append([[*p.position, *p.size, p.rotation, *p.rect, *p.color, *normal(p)] for p in scene.particles])
    return seen


def same(left, right):
    return len(left) == len(right) and all(
        len(a) == len(b) and all(len(p) == len(q) and all(abs(x - y) < 1e-6 for x, y in zip(p, q)) for p, q in zip(a, b))
        for a, b in zip(left, right))


found = recipes()
payload = json.dumps([{"particle": r.particle, "preview": asdict(r.preview), "steps": STEPS} for r in found])
result = subprocess.run(["node", "-e", SCRIPT, str(WEB / "engine.js")], input=payload, capture_output=True, text=True, check=True)
runs = [(recipe.name, python_run(recipe), browser) for recipe, browser in zip(found, json.loads(result.stdout))]
different = [name for name, ours, browser in runs if not same(ours, browser)]
empty = [name for name, ours, _ in runs if not any(ours)]
print(f"{len(runs) - len(different)}/{len(runs)} recipes agree", *different, *(f"{name} spawned nothing" for name in empty), sep="\n")
sys.exit(bool(different or empty))
