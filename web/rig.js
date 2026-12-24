const Rig = (() => {
  const engine = typeof module === "undefined" ? Engine : require("./engine.js");
  const models = ["none", "player", "one", "two"];
  const labels = {
    snapshot: "Snapshot Aim", pursuit: "Live Pursuit", tether: "Live Tether", coil: "Tiled Discharge",
    siphon: "Live Transfer", chain: "Tiled Chain", cross: "Radial Crop", fault: "Range Crop", tracks: "Step Spacing",
    path: "Snapshot Aim", relay: "Endpoint Relay", ground: "Ground Path", lane: "Range Crop",
  };
  const notes = {
    snapshot: "Locks the destination on release and follows an arc.",
    pursuit: "Turns toward the current target every game tick at 6 blocks per second.",
    tether: "Samples both ends every two ticks and joins eight-block strips.",
    coil: "Follows both terminals every two ticks during a double snap.",
    siphon: "Resamples the stream and receiving heart every two ticks.",
    chain: "Repeats each lightning leg across a three-node bend at the sampled height.",
    cross: "Clips both axes evenly around the midpoint, up to eight blocks across.",
    fault: "Clips the ground crack to 4.25 blocks and moves the three vents with it.",
    tracks: "Adds alternating paw prints at roughly 0.43-block intervals.",
    path: "Locks the destination at cast time and preserves the authored flight and impact.",
    relay: "Places the two crystals at the sampled anchors and routes the pulses between them.",
    ground: "Samples a ground destination and turns the effect toward it.",
    lane: "Crops the telegraph and beam to the horizontal range, up to ten blocks.",
  };
  const ground = kind => ["ground", "lane", "relay", "fault", "cross", "tracks"].includes(kind);
  const maxSpan = kind => ({ lane: 10, fault: 4.25, cross: 8 })[kind] || 12;
  const requiresScript = kind => ["snapshot", "pursuit", "tether"].includes(kind);
  const active = (kind, model) => kind && (requiresScript(kind) || model === "one" || model === "two");
  function hint(entry, model) {
    const kind = entry.technique;
    if (active(kind, model)) {
      const key = { none: "Fixed endpoints", player: "Forward from player", one: "Moving target", two: "Moving source and target" };
      return `<b>${labels[kind]}</b> · ${key[model]}. ${notes[kind]}`;
    }
    if (kind) return "Original animation. Select 1 or 2 points to preview " + labels[kind] + ".";
    return model === "one" || model === "two"
      ? "The effect follows each preview point. This does not change the exported particle."
      : "Original animation with a fixed emitter.";
  }

  function features(entry) {
    const kind = entry.technique, fx = entry.particle.particle_effect;
    if (kind && !Object.hasOwn(labels, kind)) throw new Error("Unknown technique: " + kind);
    const part = key => fx.components["minecraft:" + key];
    const face = part("particle_appearance_billboard"), uv = face.uv || {}, list = [];
    if (kind) list.push([labels[kind], notes[kind] + (requiresScript(kind)
      ? " Requires the Script API module in Files." : " Optional Script API mode in Files. The default works without a script.")]);
    if (["coil", "chain", "tether"].includes(kind)) list.push(["Pixel Tiling", "Repeats the motif at 16 pixels per block without stretching it."]);
    if (/\b(?:v|variable)\.yaw\b/i.test(JSON.stringify(fx.components)))
      list.push(["Cast Yaw", "Accepts variable.yaw in degrees to rotate the effect."]);
    if (entry.children?.length) list.push(["Event Chain", "Spawns child effects from the parent particle. Download the ZIP for all layers."]);
    if (part("emitter_local_space")?.position) list.push(["Local Space", "Moves with the attached emitter."]);
    if (face.facing_camera_mode === "direction_z") list.push(["Directed Plane", "The surface follows its authored normal in 3D."]);
    else if (face.facing_camera_mode?.startsWith("lookat") || face.facing_camera_mode?.startsWith("rotate"))
      list.push(["Camera Facing", "The sprite turns toward the viewing camera."]);
    if (uv.flipbook) list.push(["Flipbook", "Plays a sequence of texture frames."]);
    else if (uv.uv?.some(v => typeof v === "string" && /(?:v|variable|t|temp)\./i.test(v)))
      list.push(["Dynamic UV", "Expressions select a region of the texture atlas."]);
    if (part("particle_motion_parametric")) list.push(["Parametric Motion", "Expressions control position or rotation."]);
    if (part("particle_motion_dynamic")) list.push(["Dynamic Motion", "Uses velocity, acceleration or drag."]);
    if (part("particle_motion_collision")) list.push(["Collision", "Responds to contact. The viewer simulates a flat floor."]);
    if (fx.curves && Object.keys(fx.curves).length) list.push(["Curves", "Interpolates values along authored curves."]);
    if (!list.length) list.push(["Emitter", "Uses the base particle emitter."]);
    return list;
  }

  function recommended({ technique, preview }) {
    return technique === "tether" ? "two" : requiresScript(technique) ? "one" : preview.body ? "player" : "none";
  }

  // Shared by the preview and the downloaded Script API module. Coordinates are in blocks.
  function drive(kind, a, b, emit, ticks = 0) {
    const [dx, dy, dz] = b.map((v, i) => v - a[i]);
    const h = Math.hypot(dx, dz), length = Math.hypot(h, dy);
    if (!Number.isFinite(length) || length < 1e-6 || length > 64) return;
    const along = (fraction) => a.map((v, i) => v + (b[i] - v) * fraction);
    const bearing = Math.atan2(dz, dx) * 180 / Math.PI;
    if (kind === "siphon") {
      if (ticks >= 38) return;
      for (const receiver of [0, 1]) {
        emit(a, { linked: 1, receiver, clock: ticks / 20, bearing, distance: h, dy });
      }
    } else if (kind === "chain") {
      // Two 30-degree legs. Additional emitters only draw the extra bolt sections.
      const center = along(0.5);
      center[0] -= dz * Math.sqrt(3) / 6;
      center[1] = a[1];
      center[2] += dx * Math.sqrt(3) / 6;
      const leg = h / Math.sqrt(3);
      for (let offset = 0; offset < leg - 1e-6; offset += 2) {
        const segment = Math.min(2, leg - offset);
        emit(center, { linked: 1, distance: h, heading: bearing, segment, mid: offset + segment / 2, extra: offset ? 1 : 0 });
      }
    } else if (kind === "snapshot") {
      emit(a, { dx, dy, dz, seconds: 1.1, lift: 0.45 });
    } else if (kind === "pursuit") {
      const f = Math.min(1, 6 / 20 / length);
      emit(a, { dx: dx * f, dy: dy * f, dz: dz * f });
      if (f < 1) return along(f);
    } else if (kind === "coil") {
      if (ticks < 2 || ticks >= 14) return;
      const slope = Math.atan2(dy, h) * 180 / Math.PI;
      for (let offset = 0; offset < length - 1e-6; offset += 6) {
        const segment = Math.min(6, length - offset);
        for (const face of [1, -1]) {
          emit(along((offset + segment / 2) / length), { live: 1, face, slope, segment, clock: (ticks - 2) / 20,
            sx: h ? -dz / h * face : 0, sz: h ? dx / h * face : face });
        }
      }
    } else if (kind === "tether") {
      const angle = Math.atan2(dy, h) * 180 / Math.PI;
      for (let offset = 0; offset < length - 1e-6; offset += 8) {
        const len = Math.min(8, length - offset);
        const center = along((offset + len / 2) / length);
        for (const side of [1, -1]) {
          emit(center, { len, nx: h ? -dz / h * side : 0, nz: h ? dx / h * side : side,
            roll: angle * side, back: side < 0 ? 1 : 0, seconds: 0.105 });
        }
      }
    } else {
      const steps = Math.max(1, Math.round(h / 0.43));
      const origin = kind === "cross" ? along(0.5) : a;
      emit(origin, { linked: 1, dx, dy, dz, distance: h, bearing, yaw: bearing - 90,
        slope: Math.atan2(dy, h) * 180 / Math.PI, steps, duration: steps * 0.25 + 1.25 });
    }
  }

  function script(kind, id) {
    return `import { system, MolangVariableMap } from "@minecraft/server";

${drive}

// Call cast(sourceEntity, targetEntity) from a writable tick. Returns a cancel function.
export function cast(source, target) {
  const kind = "${kind}", dimension = source.dimension;
  const point = entity => {
    const {x, y, z} = ${ground(kind) ? "entity.location" : "entity.getHeadLocation()"};
    return [x, y, z];
  };
  function emit([x, y, z], values) {
    const map = new MolangVariableMap();
    for (const [key, value] of Object.entries(values)) map.setFloat("variable." + key, value);
    dimension.spawnParticle("${id}", {x, y, z}, map);
  }
  let pos, timer, ticks = 0;
  const cancel = () => { if (timer !== undefined) system.clearRun(timer); timer = undefined; };
  function step() {
    if (!source.isValid || !target.isValid || source.dimension.id !== dimension.id ||
        target.dimension.id !== dimension.id) return;
    const follows = ["tether", "coil", "siphon"].includes(kind);
    const interval = follows ? 2 : 1;
    pos = drive(kind, pos || point(source), point(target), emit, ticks);
    ticks += interval;
    if ((pos || follows) && ticks < ({ coil: 14, siphon: 38 }[kind] || 80)) timer = system.runTimeout(step, interval);
  }
  step();
  return cancel;
}
`;
  }

  // Local emitter coordinates. With one moving target the source stays fixed.
  function endpoints(model, span, time, period, kind) {
    const phase = 2 * Math.PI * time / period, wave = Math.sin(phase), cross = Math.sin(2 * phase);
    const a = [-span / 2, 0, 0], b = [span / 2, 0, 0];
    if (model === "player") return [[0, 0, 0], [0, 0, span]];
    const scale = Math.min(span / 4, 1);
    if (model === "two") {
      a[0] += scale * 0.55 * wave;
      a[1] = -scale * 0.56 * cross;
      a[2] = scale * 0.65 * cross;
    }
    if (model === "one" || model === "two") {
      b[0] -= scale * 0.5 * wave;
      b[1] = scale * 0.78 * wave;
      b[2] = -scale * 0.68 * cross;
    }
    if (!["pursuit", "tether", "siphon", "coil"].includes(kind) && (model === "one" || model === "two")) {
      // Alternate the sampled bearing on consecutive casts, keeping the range exact.
      const angle = 0.30 * Math.cos(phase / 2);
      for (const point of [a, b]) {
        const [x, , z] = point;
        const pivot = model === "one" ? -span / 2 : 0;
        point[0] = pivot + (x - pivot) * Math.cos(angle) - z * Math.sin(angle);
        point[2] = z * Math.cos(angle) + (x - pivot) * Math.sin(angle);
      }
    }
    if (ground(kind) || kind === "chain") a[1] = b[1] = 0;
    return [a, b];
  }

  class Link extends engine.Scene {
    constructor(file, preview, kind, model, span) {
      span = Math.min(maxSpan(kind), span);
      const width = Math.max(4, span + 2.6);
      const minPeriod = { coil: 0.8, pursuit: span / 6 + 0.4, tracks: span / 0.43 * 0.25 + 1.35,
        siphon: 1.9, snapshot: 1.3, relay: 3 }[kind] || 0;
      const floor = ground(kind) ? 0 : 1.25;
      super(file, { ...preview, every: Math.ceil(Math.max(preview.every, minPeriod) * 10 - 1e-8) / 10,
        width, floor, front: 0, height: Math.max(4, width * 0.68),
        focus: [0, 1.25, model === "player" ? span / 2 : 0] });
      Object.assign(this, { file, kind, model, span, next: Infinity, frame: 0 });
    }
    get previewStep() { return 1 / 60; }
    get cycle() {
      return this.preview.every * (["one", "two"].includes(this.model) &&
        !["pursuit", "tether", "siphon", "coil"].includes(this.kind) ? 2 : 1);
    }
    points() { return endpoints(this.model, this.span, this.time, this.preview.every, this.kind); }
    step(dt = this.previewStep) {
      const frame = this.frame++ % Math.max(6, Math.round(this.preview.every * 60));
      if (frame === 0 || (this.kind === "pursuit" && this.pos && frame % 3 === 0) ||
          (["tether", "coil", "siphon"].includes(this.kind) && frame % 6 === 0)) {
        const [a, b] = this.points();
        this.pos = drive(this.kind, frame === 0 ? a : this.pos || a, b, (origin, variables) => {
          const part = new engine.Scene(this.file, { ...this.preview, variables, every: 0 });
          Object.assign(part, { origin, depth: 1 });
          this.children.push(part);
        }, frame / 3);
      }
      super.step(dt);
    }
  }

  // Ordinary recipes keep their authored coordinates relative to each preview locator.
  function compose(scene, model) {
    const linked = scene instanceof Link;
    const particles = scene.sprites(), preview = { ...scene.preview };
    const points = linked ? scene.points() : [];
    if (!linked && (model === "one" || model === "two")) {
      const phase = scene.time * 2 * Math.PI / (preview.every || 3);
      const radius = preview.width * (model === "two" ? 0.24 : 0.18);
      points.push([radius * Math.cos(phase), 0, radius * Math.sin(phase)]);
      if (model === "two") points.push(points[0].map(v => -v));
    }
    const markers = [];
    if (linked && model !== "player") {
      const [a, b] = points;
      preview.sight = [[a[0] - 0.4, a[1] + 1.68, a[2] + 0.22], [b[0], b[1] + 1.25, b[2]]];
    }
    if (model === "one" || model === "two") {
      const size = Math.min(0.22, preview.width * 0.045);
      points.forEach(([x, y, z], i) => {
        if (linked && model === "one" && i === 0) return;
        markers.push([x - size / 2, y + preview.floor - size / 2, size, size,
          i ? "#ffb454" : "#58d4ff", size, z + (preview.front || 0)]);
      });
    }
    return { markers, points, preview: !linked && points.length ? { ...preview, width: preview.width * 1.5 } : preview,
      particles: linked || !points.length ? particles : points.flatMap(offset => particles.map(p =>
        ({ ...p, position: p.position.map((v, i) => v + offset[i]) }))) };
  }

  return { models, labels, maxSpan, requiresScript, active, hint, features, recommended, drive, script, endpoints, Link, compose };
})();
if (typeof module !== "undefined") module.exports = Rig;
