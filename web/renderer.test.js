const assert = require("node:assert/strict");
const test = require("node:test");
const { Scene, tune } = require("./engine.js");
const { axes, facesViewer, views, camera, thumbnail, sampleBounds } = require("./stage.js");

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

test("speed tuning keeps a directed arrow tangent to its orbit", () => {
  const angle = "(variable.particle_age * -420)";
  const radial = [`Math.cos(${angle})`, 0, `Math.sin(${angle})`];
  const file = { particle_effect: { components: {
    "minecraft:emitter_rate_instant": { num_particles: 1 },
    "minecraft:particle_motion_parametric": { relative_position: [...radial] },
    "minecraft:particle_appearance_billboard": {
      size: [0.14, 0.09], facing_camera_mode: "direction_z",
      direction: { mode: "custom", custom_direction: radial },
    },
  } } };
  const scene = new Scene(tune(file, { speed: 2 }), { every: 8 }, () => 0.3);
  scene.step();
  scene.step();
  const [p] = scene.particles;
  const { right } = axes(p.normal, 0);
  assert.ok(Math.abs(right[0] - p.position[2]) < 1e-6);
  assert.ok(Math.abs(right[2] + p.position[0]) < 1e-6);
});

test("a directed link is only visible from its front", () => {
  assert.equal(facesViewer([0, 0, -1]), false);
  assert.equal(facesViewer([0, 0, 1]), true);
  assert.equal(facesViewer([1, 0, 0], [-1, 0, 5]), false);
  assert.equal(facesViewer([1, 0, 0], [1, 0, 5]), true);
  assert.equal(facesViewer(undefined), true);
});

test("camera-facing parts indexed by birth keep every slot across slow frames and repeats", () => {
  for (const fps of [10, 14, 20, 60]) {
    const scene = makeScene({
      emitter_rate_steady: { spawn_rate: 60, max_particles: 24 },
      emitter_lifetime_once: { active_time: 0.423 },
      particle_lifetime_expression: { max_lifetime: "1.55-v.emitter_age" },
      particle_initialization: { per_update_expression: "v.birth=1.55-v.particle_lifetime;v.j=Math.floor(v.birth*20-0.001);" },
      particle_motion_parametric: { relative_position: ["v.j", 0, 0] },
      particle_appearance_billboard: { facing_camera_mode: "lookat_xyz", size: [0.1, 0.1] },
    });
    scene.preview.every = 2;
    for (let frame = 1; frame <= 3 * fps; frame++) {
      scene.advance(1 / fps);
      if (frame === fps || frame === 3 * fps) {
        const slots = new Set(scene.particles.map(p => p.position[0]));
        assert.deepEqual([...slots], [0, 1, 2, 3, 4, 5, 6, 7], fps + " fps at frame " + frame);
      }
    }
  }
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

test("shelf uses the diagonal camera and only models body-wrapping effects", () => {
  const options = (name, tags, body = true) => thumbnail({ name, tags, preview: { body } });
  const rings = options("effect_levitation_rings", ["magic", "orbit"]);
  assert.deepEqual([rings.yaw, rings.pitch], views(400, 400, { mode: "four" })[2].slice(4));
  assert.equal(rings.body, true);
  assert.equal(options("storm_lock", ["structure", "glow"]).body, true);
  assert.equal(options("hammer_quake", ["burst", "structure"]).body, false);
  assert.equal(options("effect_darkness", ["magic", "orbit"]).body, false);
  assert.equal(options("gale_cut", ["trail", "glow"]).body, false);
  assert.equal(options("whirlwind", ["orbit"], false).body, false);
});

test("three cameras share the frame without gaps on wide and narrow canvases", () => {
  const single = { mode: "orbit", yaw: 23, pitch: 14 };
  assert.deepEqual(views(480, 320, single), [[0, 0, 480, 320, 23, 14]]);
  for (const [width, height] of [[1080, 360], [811, 421], [375, 411]]) {
    for (const layout of ["row", "split"]) {
      const panels = views(width, height, { mode: "three", layout });
      assert.equal(panels[0][2], layout === "split" ? width : Math.floor(width / 3));
      assert.deepEqual(panels.map((panel) => panel.slice(4)), [[0, 4], [35, 22], [45, 64]]);
      let area = 0;
      for (const [i, [x, y, w, h]] of panels.entries()) {
        assert.ok(x >= 0 && y >= 0 && x + w <= width && y + h <= height);
        area += w * h;
        for (const [a, b, c, d] of panels.slice(0, i)) {
          assert.ok(x + w <= a || a + c <= x || y + h <= b || b + d <= y);
        }
      }
      assert.equal(area, width * height);
    }
  }
});

test("4-view keeps the player in the top left and preserves the three exterior angles", () => {
  for (const [w, h] of [[720, 720], [801, 413], [375, 487]]) {
    const x = Math.floor(w / 2), y = Math.floor(h / 2);
    for (const layout of ["row", "split"]) {
      assert.deepEqual(views(w, h, { mode: "four", layout }), [
        [0, y, x, h - y, 180, 0, true], [x, y, w - x, h - y, 0, 4],
        [0, 0, x, y, 35, 22], [x, 0, w - x, y, 45, 64],
      ]);
    }
  }
});

test("first person looks along positive Z from a fixed eye height regardless of zoom", () => {
  const preview = { width: 4, height: 3 };
  const first = camera(preview, 1, { player: true, zoom: 1 });
  assert.deepEqual(first.eye, [0, 1.68, 0]);
  assert.deepEqual(first, camera({ ...preview, focus_z: 5 }, 1, { player: true, zoom: 1 }));
  const external = { yaw: 0, pitch: 0, zoom: 1 };
  const offset = camera({ ...preview, focus_z: 5 }, 1, external).eye[2] - camera(preview, 1, external).eye[2];
  assert.ok(Math.abs(offset - 5) < 1e-9);
  assert.deepEqual(first, camera(preview, 1, { player: true, zoom: 3, yaw: 42, pitch: 18 }));
  assert.equal(first.lens[11], 1);
  assert.ok(first.lens[0] < 0);
  assert.ok(Math.abs(first.lens[5] * 1.68 + first.lens[13]) < 1e-9);
});

test("recording starts from the live particles and advances its own emitter clocks", () => {
  const live = makeScene({
    emitter_rate_steady: { spawn_rate: 20, max_particles: 20 },
    emitter_lifetime_once: { active_time: 1 },
    particle_lifetime_expression: { max_lifetime: 2 },
    particle_motion_parametric: { relative_position: ["variable.particle_age", 0, 0] },
    particle_appearance_billboard: { size: [0.1, 0.1] },
  });
  live.advance(0.13);
  const movie = live.fork();
  assert.deepEqual(movie.particles, live.particles);
  assert.equal(movie.particles[0].env.parent, movie.emitters[0].env);
  movie.advance(0.1);
  assert.equal(live.time, 0.13);
  assert.equal(live.emitters[0].env.get("variable.emitter_age"), 0.13);
  assert.equal(live.particles[0].env.get("variable.particle_age"), 0.13);
  assert.equal(live.particles.length, 2);
  assert.equal(movie.particles.length, 4);
  assert.notDeepEqual(movie.particles[0].position, live.particles[0].position);
});

test("atlas samples stay inside the selected sprite even at antialiased edges", () => {
  const limits = [0.5 / 16, 144.5 / 208, 15.5 / 16, 159.5 / 208];
  assert.deepEqual(sampleBounds([0, 144, 16, 16], 16, 208), limits);
  assert.deepEqual(sampleBounds([16, 160, -16, -16], 16, 208), limits);
  assert.deepEqual(sampleBounds([1, 2, 1, 1], 8, 8), [1.5 / 8, 2.5 / 8, 1.5 / 8, 2.5 / 8]);
});

test("slow startup frames do not skip directed faces on the first play", () => {
  const scene = makeScene({
    emitter_rate_steady: { spawn_rate: 40, max_particles: 118 },
    emitter_lifetime_once: { active_time: 2.91 },
    particle_lifetime_expression: { max_lifetime: "4 - v.emitter_age" },
    particle_motion_parametric: {
      relative_position: ["Math.floor((4 - v.particle_lifetime) * 20 - 0.001)", 0, 0],
    },
    particle_appearance_billboard: { size: [0.2, 0.2], facing_camera_mode: "direction_z" },
  });
  scene.preview.every = 4.2;
  for (const dt of [0.1, 1 / 60]) {
    for (let i = 0; i < Math.round(2 / dt); i++) scene.advance(dt);
    const slots = new Set(scene.particles.map(p => p.position[0]));
    for (let i = 0; i < 22; i++) assert.ok(slots.has(i), "missing face " + i);
    for (let i = 0; i < 132; i++) scene.advance(1 / 60);
  }
});

test("style filters can overlap across recipe families without losing the primary shelf", () => {
  const styles = require("../skills/minecraft-particle/tools/styles.json");
  for (const [name, tags] of Object.entries(styles)) {
    assert.ok(tags.length && tags.length === new Set(tags).size, name);
    for (const tag of tags) {
      assert.match(tag, /^[a-z]+$/);
      assert.ok(!["all", "good", "bad", "simple", "general", "snowstorm"].includes(tag), name);
    }
  }
  for (const name of ["simple_speed", "effect_speed_streaks"]) {
    assert.ok(styles[name].includes("orbit"));
    assert.ok(styles[name].includes("trail"));
  }
  assert.equal(styles.snowstorm_leaves[0], styles.petals[0]);
});

test("per-update variables can resolve to the last particle at draw time, temps stay local", () => {
  const scene = makeScene({
    emitter_rate_steady: { spawn_rate: 30, max_particles: 2 },
    particle_initialization: { per_update_expression: "v.width = v.particle_age;" },
    particle_motion_parametric: { relative_position: ["v.width", 0, 0] },
    particle_appearance_billboard: {
      size: ["v.width", "t.width = v.particle_age;return t.width;"],
      uv: { uv: ["t.width ?? 42", 0] },
    },
  });
  scene.step();
  scene.step();
  const [older, newer] = scene.particles;
  assert.deepEqual(older.size, [newer.age, older.age]);
  assert.equal(older.position[0], older.age);
  assert.equal(older.rect[0], 42);
});

test("size tuning scales only the result of a compiled billboard expression", () => {
  const file = { particle_effect: { components: {
    "minecraft:emitter_rate_instant": { num_particles: 1 },
    "minecraft:particle_appearance_billboard": { size: ["t.w=2;return t.w + 1;", 1] },
  } } };
  const scene = new Scene(tune(file, { size: 2 }), {}, () => 0.3);
  scene.step();
  assert.deepEqual(scene.particles[0].size, [6, 2]);
});

test("only exactly vertical direction_z normals reverse their Y facing", () => {
  for (const z of [0, 0.1, 0.7, 1.5]) {
    for (const y of [1, -1]) {
      const scene = makeScene({
        emitter_rate_instant: { num_particles: 1 },
        particle_appearance_billboard: {
          size: [1, 1], facing_camera_mode: "direction_z",
          direction: { mode: "custom", custom_direction: [0, y, z] },
        },
      });
      scene.step();
      assert.equal(facesViewer(scene.particles[0].normal, [1, 3, 1]), z === 0 ? y < 0 : y > 0);
    }
  }
});

function eventScene(emitterEvents, particleEvents) {
  const basic = {
    "minecraft:emitter_lifetime_once": { active_time: 0.1 },
    "minecraft:emitter_rate_instant": { num_particles: 1 },
    "minecraft:particle_lifetime_expression": { max_lifetime: 0.2 },
    "minecraft:particle_appearance_billboard": { size: [1, 1] },
  };
  const file = { particle_effect: {
    events: { flash: { particle_effect: { type: "emitter", effect: "test:light", pre_effect_expression: "v.height=2;" } } },
    components: { ...basic,
      "minecraft:emitter_lifetime_events": emitterEvents,
      "minecraft:particle_lifetime_events": particleEvents,
      "minecraft:particle_motion_parametric": { relative_position: ["-math.sin(v.yaw)*3", 0, 0] },
    },
  } };
  const light = { particle_effect: { components: { ...basic,
    "minecraft:emitter_shape_point": { offset: ["v.yaw??0", "v.height", 0] },
  } } };
  return new Scene(file, { variables: { yaw: 90 } }, Math.random,
    new Map([["test:light", { file: light, offset: 16 }]]));
}

test("particle timeline snapshots position, isolates variables and survives recording forks", () => {
  const scene = eventScene({}, { timeline: { "0.05": "flash", "0.10": ["flash"] } });
  scene.advance(0.08);
  assert.equal(scene.children.length, 1);
  const child = scene.sprites()[1];
  assert.deepEqual(child.position, [-3, 2, 0]);
  assert.equal(child.rect[1], 16);
  assert.equal(scene.sprites()[1].rect[1], 16);
  const copy = scene.fork();
  copy.advance(0.06);
  assert.equal(copy.children.length, 2);
  assert.equal(scene.children.length, 1);
  copy.advance(0.5);
  assert.equal(copy.sprites().length, 0);
  assert.equal(scene.sprites().length, 2);
});

test("emitter and particle creation, timeline and expiration events fire once", () => {
  const events = { creation_event: "flash", timeline: { "0.04": "flash" }, expiration_event: "flash" };
  const scene = eventScene(events, events);
  scene.advance(0.02);
  assert.equal(scene.children.length, 2);
  scene.advance(0.11);
  assert.equal(scene.children.length, 5);
  scene.advance(0.10);
  assert.equal(scene.children.filter(child => child.time === 0).length, 1);
  scene.advance(0.5);
  assert.equal(scene.children.length, 0);
});

const Rig = require("./rig.js");

test("model recommendations and ordinary locators leave authored particles intact", () => {
  const preview = { body: true, width: 2, floor: 0.5, every: 2 };
  assert.equal(Rig.recommended({ preview }), "player");
  assert.equal(Rig.recommended({ preview, technique: "tether" }), "two");
  assert.equal(Rig.recommended({ preview, technique: "pursuit" }), "one");
  const source = { position: [0, 0, 0] }, scene = { preview, time: 0, sprites: () => [source] };
  for (const [model, count] of [["none", 0], ["player", 0], ["one", 1], ["two", 2]]) {
    const view = Rig.compose(scene, model);
    assert.equal(view.markers.length, count);
    assert.equal(view.particles.length, Math.max(1, count));
  }
  assert.deepEqual(source.position, [0, 0, 0]);
  assert.equal(preview.width, 2);
});

test("fractional spans split at the texture boundary and keep opposite faces paired", () => {
  for (const [kind, width, key] of [["tether", 8, "len"], ["coil", 6, "segment"]]) {
    for (const length of [0, 0.625, width, width + 0.25, 12]) {
      const calls = [];
      Rig.drive(kind, [1, 2, 3], [1, 2 + length, 3], (point, vars) => calls.push({ point, vars }), 4);
      assert.equal(calls.length, 2 * Math.ceil(length / width));
      let cursor = 2;
      for (let i = 0; i < calls.length; i += 2) {
        const { point, vars } = calls[i];
        assert.deepEqual(point, calls[i + 1].point);
        assert.equal(point[1], cursor + vars[key] / 2);
        assert.equal(vars.roll ?? vars.slope, 90);
        cursor += vars[key];
      }
      assert.equal(cursor, 2 + length);
    }
  }
});

test("pursuit turns toward a new target and stops at the destination", () => {
  const noop = () => {};
  const pos = Rig.drive("pursuit", [0, 0, 0], [1, 0, 0], noop);
  assert.deepEqual(pos, [0.3, 0, 0]);
  assert.deepEqual(Rig.drive("pursuit", pos, [0.3, 1, 0], noop), [0.3, 0.3, 0]);
  const done = Rig.drive("pursuit", pos, [0.3, 0, 0.05], (_, vars) => assert.equal(vars.dz, 0.05));
  assert.equal(done, undefined);
});

test("linked recording forks keep their own moving endpoints, emitters and clock", () => {
  const file = { particle_effect: { components: {
    "minecraft:emitter_rate_instant": { num_particles: 1 },
    "minecraft:emitter_lifetime_once": { active_time: 0.05 },
    "minecraft:particle_lifetime_expression": { max_lifetime: "v.seconds" },
    "minecraft:particle_appearance_billboard": { size: ["v.len/2", 0.25] },
  } } };
  const link = new Rig.Link(file, { every: 4 }, "tether", "two", 9);
  link.step();
  const copy = link.fork(), before = Rig.compose(link, "two");
  assert.equal(before.particles.length, 4);
  copy.advance(0.5);
  assert.notDeepEqual(copy.points(), before.points);
  assert.deepEqual(link.points(), before.points);
  assert.equal(link.frame, 1);
  assert.ok(copy.sprites().length);
  assert.ok(copy.children.length <= 4);
});

test("the downloadable driver uses the same variables and stops on dimension change", () => {
  const emitted = [], jobs = [];
  const system = { runTimeout: f => jobs.push(f), clearRun() {} };
  class Vars { setFloat(key, value) { this[key] = value; } }
  const source = Rig.script("tether", "mcfx:test").replace(/^import .*;/, "").replace("export function", "function");
  const cast = new Function("system", "MolangVariableMap", source + "\nreturn cast;")(system, Vars);
  const dimension = { id: "a", spawnParticle: (...args) => emitted.push(args) };
  const entity = x => ({ isValid: true, dimension, getHeadLocation: () => ({ x, y: 1, z: 0 }) });
  const target = entity(6.5);
  cast(entity(0), target);
  assert.equal(emitted.length, 2);
  assert.equal(emitted[0][0], "mcfx:test");
  assert.equal(emitted[0][2]["variable.len"], 6.5);
  target.dimension = { id: "b" };
  jobs.shift()();
  assert.equal(jobs.length, 0);
  assert.equal(emitted.length, 2);
});

test("point paths distinguish changing distance, rotation, translation and stillness", () => {
  const sample = (path, t, model = "two") => Rig.endpoints(model, 4, t, 4, "tether", path);
  const length = ([a, b]) => Math.hypot(...a.map((x, i) => x - b[i]));
  for (const path of Rig.paths) {
    assert.deepEqual(sample(path, 0, "one")[0], sample(path, 1, "one")[0]);
    assert.equal(Rig.endpoints("two", 4, 1, 4, "ground", path).every(p => p[1] === 0), true);
  }
  assert.deepEqual(sample("still", 0), sample("still", 1));
  assert.notDeepEqual(sample("slide", 0), sample("slide", 1));
  assert.equal(length(sample("slide", 1)), 4);
  assert.equal(length(sample("orbit", 1)), 4);
  assert.ok(length(sample("pulse", 1)) > length(sample("pulse", 3)));
  assert.notEqual(sample("wave", 1)[1][1], 0);
});

test("point opacity and speed are independent of particle simulation and recording", () => {
  const file = { particle_effect: { components: {} } };
  const scene = new Rig.Link(file, { every: 4 }, "tether", "two", 4, { path: "pulse" });
  scene.time = 1;
  const copy = scene.fork();
  scene.setPointSpeed(0.5);
  assert.deepEqual(scene.points(), copy.points());
  assert.equal(copy.pointSpeed, 1);
  scene.time = copy.time = 2;
  assert.notDeepEqual(scene.points(), copy.points());
  scene.particles.push({ position: [0, 0, 0] });
  const hidden = Rig.compose(scene, "two", { opacity: 0 });
  const dim = Rig.compose(scene, "two", { opacity: 35 });
  assert.equal(dim.markerAlpha, 0.35);
  assert.equal(dim.markers.length, 2);
  assert.equal(hidden.markers.length, 0);
  assert.deepEqual(hidden.particles, dim.particles);
  assert.deepEqual(hidden.points, dim.points);
  assert.equal(Rig.cycle(scene, { model: "two", path: "pulse", pointSpeed: 0.5 }), 8);
  assert.equal(Rig.cycle(scene, { model: "two", path: "still", pointSpeed: 0.5 }), 4);
});

test("linked preview timing leaves the chosen repeat independent of the default minimum", () => {
  const file = { particle_effect: { components: {} } }, preview = { every: 0.6 };
  assert.equal(new Rig.Link(file, preview, "coil", "two", 4).preview.every, 0.8);
  assert.equal(new Rig.Link(file, preview, "coil", "two", 4, { customRepeat: true }).preview.every, 0.6);
  assert.equal(preview.every, 0.6);
});

test("grapple feeds links from the source, latches on an intervening entity and returns", () => {
  const code = Rig.script("grapple", "mcfx:grapple").replace(/^import .*;/, "").replace(/export \{.*\};/, "");
  let tick;
  const system = { runInterval(fn) { tick = fn; }, clearRun() { tick = null; } };
  class Vars { setFloat(key, value) { this[key] = value; } }
  const { grapple, fitChain } = new Function("system", "MolangVariableMap",
    code + "\nreturn { grapple, fitChain };")(system, Vars);
  const strips = [], steps = [];
  const point = x => ({ x, y: 0, z: 0 });
  const dimension = {
    id: "a", spawnParticle: (...args) => strips.push(args),
    getBlockFromRay: () => undefined,
    getEntitiesFromRay: p => p.x >= 0.4 ? [{ entity: hit, distance: 0.1 }] : [],
  };
  const source = { id: "s", dimension, isValid: true, getHeadLocation: () => point(0) };
  const hit = { id: "h", dimension, isValid: true, location: point(0.6) };
  // Across both link and atlas boundaries, each strip begins at a fixed
  // distance behind the tip. Only the edge buried in the source can move.
  for (const length of [0.2, 0.74, 0.76, 5.99, 6, 6.01, 9.2, 6.2, 1.14]) {
    strips.length = 0;
    const count = fitChain(dimension, point(0), point(length), 1);
    assert.equal(count, Math.ceil(length / 0.75));
    let cursor = length;
    for (let i = 0; i < strips.length; i += 2) {
      const [id, at, vars] = strips[i], back = strips[i + 1][2];
      assert.equal(id, "mcfx:grapple");
      const width = vars["variable.width"];
      assert.ok(Math.abs(at.x + width / 2 - cursor) < 1e-8);
      assert.equal(vars["variable.height"], 7 / 16);
      assert.equal(width * 16, 12 * vars["variable.copies"] - vars["variable.trim"]);
      assert.equal(back["variable.trim"], vars["variable.trim"]);
      assert.equal(back["variable.back"], 1);
      if (i + 2 < strips.length) assert.equal(width, 6);
      cursor -= width;
    }
    assert.ok(cursor <= 1e-8 && cursor > -1 / 16 - 1e-8);
  }
  const free = { ...source, dimension: { ...dimension, getEntitiesFromRay: () => [] } };
  const flight = [];
  grapple(free, point(5.2), { onStep: step => flight.push(step) });
  for (let i = 0; tick && i < 80; i++) tick();
  assert.equal(flight[0].tip.x, 0.26);
  assert.equal(flight[19].state, "hold");
  assert.equal(flight[37].state, "return");
  assert.ok(Math.abs(flight[38].tip.x - 5) < 1e-9);
  assert.equal(flight.at(-1).state, "done");
  grapple(source, point(5), { hold: 2, onStep: step => steps.push(step) });
  tick(); tick(); tick();
  assert.equal(steps.at(-1).state, "hold");
  assert.equal(steps.at(-1).tip.x, 0.62);
  hit.location = point(1.1);
  tick();
  assert.ok(Math.abs(steps.at(-1).tip.x - 1.12) < 1e-9);
  for (let i = 0; tick && i < 10; i++) tick();
  assert.equal(steps.at(-1).state, "done");
  assert.equal(tick, null);
});

test("offset volley sends opposite hands along the live bearing and height", () => {
  const calls = [], start = [1, 2, 3];
  Rig.drive("converge", start, [1, 5, 8], (at, vars) => calls.push({ at, vars }), 10);
  assert.deepEqual(calls.filter(c => c.vars.role === 0).map(c => c.vars.side), [-1, 1]);
  for (const { at, vars } of calls) {
    assert.deepEqual(at, start);
    assert.deepEqual([vars.bearing, vars.distance, vars.dy, vars.clock], [90, 5, 3, 0.5]);
  }
  Rig.drive("converge", start, [1, 5, 8], () => assert.fail("emitted after expiry"), 32);
});

test("two-point eye clears every blue corner without removing the marker", () => {
  const file = { particle_effect: { components: {} } };
  for (const path of Rig.paths) for (const span of [0.5, 4, 12]) {
    const scene = new Rig.Link(file, { every: 4 }, "tether", "two", span, { path });
    for (let frame = 0; frame < 100; frame++) {
      scene.time = frame * 0.04;
      const { markers, preview } = Rig.compose(scene, "two");
      assert.equal(markers.length, 2);
      const [eye, aim] = preview.sight, [x, y, w, h, color, depth, z] = markers[0];
      assert.equal(color, "#58d4ff");
      assert.deepEqual(Rig.compose(scene, "two", { opacity: 0 }).preview.sight, preview.sight);
      for (const u of [x, x + w]) for (const v of [y, y + h]) for (const t of [z - depth / 2, z + depth / 2]) {
        const dot = [u, v, t].reduce((sum, pos, i) => sum + (pos - eye[i]) * (aim[i] - eye[i]), 0);
        assert.ok(dot < 0);
      }
    }
  }
});

test("Twin Shackle emits one contact and keeps both arms attached through the child's 3.2s lifetime", () => {
  const code = Rig.script("shackle", "mcfx:twin_shackle").replace(/^import .*;/, "").replace("export function", "function");
  let step, tick = 0;
  const calls = [], system = { runInterval(fn) { step = fn; }, clearRun() { step = undefined; } };
  class Vars { setFloat(key, value) { this[key.slice(9)] = value; } }
  const cast = new Function("system", "MolangVariableMap", code + "\nreturn cast;")(system, Vars);
  const dimension = { id: "a", spawnParticle: (id, at, vars) => calls.push({ tick, id, at, vars }) };
  const source = { dimension, isValid: true, getHeadLocation: () => ({ x: 0, y: 1.68, z: 0 }) };
  const target = { dimension, isValid: true, location: { x: 0, y: 0, z: 5 } };
  cast(source, target);
  for (; step && tick < 120; tick++) {
    if (tick === 20) target.location.z = 7;
    step();
  }
  assert.equal(step, undefined);
  const impact = calls.filter(c => c.vars.impact);
  assert.equal(impact.length, 1);
  assert.equal(impact[0].at.z, 5);
  for (let t = impact[0].tick; t <= impact[0].tick + 66; t++) {
    const arms = calls.filter(c => c.tick === t && c.vars.back === 0);
    assert.equal(arms.length, 2);
    for (const { at, vars, id } of arms) {
      assert.equal(id, "mcfx:twin_shackle");
      const { right } = axes([vars.nx, vars.ny, vars.nz], vars.roll);
      assert.ok(Math.abs(at.z + vars.width / 2 * right[2] - 5) < 1e-8);
    }
  }
});

test("low and foot-based point paths keep the cubes and the eye above the floor", () => {
  const cinder = { width: 4.45, height: 3.1, floor: 0, body: true, every: 1.35 };
  const scene = { preview: cinder, time: 0, sprites: () => [] };
  for (const preview of [cinder, { ...cinder, width: 9.6, body: false }, { ...cinder, width: 1.2, floor: 0.02, body: false }]) {
    scene.preview = preview;
    for (const path of Rig.paths) for (let i = 0; i < 120; i++) {
      scene.time = preview.every * i / 120;
      const view = Rig.compose(scene, "two", { path });
      assert.ok(view.markers.every(m => m[1] >= 0));
      assert.ok(view.preview.sight[0][1] >= (preview.body ? 1 : 0.2));
      assert.deepEqual(view.preview.sight, Rig.compose(scene, "two", { path, opacity: 0 }).preview.sight);
    }
  }
  scene.preview = cinder;
  assert.equal(Rig.compose(scene, "two", { path: "still" }).preview.sight[0][1], 1.68);
  const ground = new Rig.Link({ particle_effect: { components: {} } }, cinder, "lane", "two", 4);
  const view = Rig.compose(ground, "two");
  assert.equal(view.preview.floor, 0);
  assert.ok(view.markers.every(m => m[1] >= 0));
});
