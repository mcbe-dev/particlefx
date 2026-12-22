const assert = require("node:assert/strict");
const test = require("node:test");
const { Scene } = require("./engine.js");
const { axes, facesViewer } = require("./stage.js");

function makeScene(parts) {
  const components = Object.fromEntries(Object.entries(parts).map(([key, value]) => [`minecraft:${key}`, value]));
  return new Scene({ particle_effect: { components } }, { every: 8 }, () => 0.3);
}

test("custom direction is evaluated per particle and follows its age", () => {
  const scene = makeScene({
    emitter_rate_instant: { num_particles: 1 },
    particle_appearance_billboard: {
      size: [0.15, 0.1], facing_camera_mode: "direction_z",
      direction: { mode: "custom", custom_direction: ["variable.particle_age", 0, 1] },
    },
  });
  for (let i = 0; i < 3; i++) {
    scene.step();
    const [p] = scene.particles;
    assert.deepEqual(p.normal, [p.age, 0, 1]);
  }
});

test("a directed link is only visible from its front", () => {
  assert.equal(facesViewer([0, 0, -1]), false);
  assert.equal(facesViewer([0, 0, 1]), true);
  assert.equal(facesViewer([1, 0, 0], [-1, 0, 5]), false);
  assert.equal(facesViewer([1, 0, 0], [1, 0, 5]), true);
  assert.equal(facesViewer(undefined), true);
});

test("steady links share the emitter age when two births fall in one frame", () => {
  const scene = makeScene({
    emitter_rate_steady: { spawn_rate: 30, max_particles: 34 },
    emitter_lifetime_once: { active_time: 1.15 },
    particle_lifetime_expression: { max_lifetime: "5 - variable.emitter_age" },
    particle_motion_parametric: { relative_position: ["Math.floor((5 - variable.particle_lifetime) * 30 + 0.01)", 0, 0] },
    particle_appearance_billboard: { size: [0.1, 0.1], uv: { uv: [0, 0] } },
  });
  // Seconds read from independent time markers in the second paired capture.
  for (const age of [0.03606, 0.08636, 0.11646, 0.15164, 0.1776, 0.2078, 0.25214, 0.27057, 0.35097]) {
    scene.advance(age - scene.time);
  }
  assert.deepEqual(scene.particles.map((p) => p.position[0]), [1, 2, 3, 4, 5, 6, 7, 8, 10, 10]);
  assert.equal(scene.advance(0), false);
  assert.equal(scene.time, 0.35097);
});

test("a tilted link keeps its plane and size when rolled", () => {
  for (const normal of [[1, 2, -3], [0, 1, 0], [0, -1, 0], [0, 0, 1]]) {
    for (const roll of [0, 18.675, 90]) {
      const { right, up } = axes(normal, roll);
      const dot = (a, b) => a.reduce((sum, x, i) => sum + x * b[i], 0);
      for (const axis of [right, up]) {
        assert.ok(Math.abs(dot(axis, normal)) < 1e-9);
        assert.ok(Math.abs(Math.hypot(...axis) - 1) < 1e-9);
      }
      assert.ok(Math.abs(dot(right, up)) < 1e-9);
    }
  }
});
