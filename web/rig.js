const Rig = (() => {
  const engine = typeof module === "undefined" ? Engine : require("./engine.js");
  const paths = ["wave", "orbit", "pulse", "slide", "still"];
  const hasPoints = model => model === "one" || model === "two";
  const models = ["none", "player", "one", "two"];
  const labels = {
    shackle: "Twin Shackle", grapple: "Adaptive Chain", snapshot: "Snapshot Aim", pursuit: "Live Pursuit", tether: "Live Tether", coil: "Tiled Discharge",
    siphon: "Live Transfer", chain: "Tiled Chain", converge: "Offset Volley", cross: "Radial Crop", fault: "Range Crop", tracks: "Step Spacing",
    path: "Snapshot Aim", relay: "Endpoint Relay", ground: "Ground Path", lane: "Range Crop",
  };
  const notes = {
    shackle: "Two chains meet at the target. An event binds the impact position for 3.2 seconds before both chains retract.",
    grapple: "Feeds fixed-size links from the source with the leading link locked to the tip. The preview latches onto the marker. In game the first entity or block stops the chain before it retracts.",
    snapshot: "Locks the destination on release and follows an arc.",
    pursuit: "Turns toward the current target every game tick at 6 blocks per second.",
    tether: "Samples both ends every two ticks and joins eight-block strips.",
    coil: "Follows both terminals every two ticks during a double snap.",
    siphon: "Updates the stream and the effect at its destination every two ticks.",
    chain: "Repeats each lightning leg across a three-node bend at the sampled height.",
    converge: "Launches from both sides of the source and converges on the moving target.",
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
  const requiresScript = kind => ["snapshot", "pursuit", "tether", "grapple", "shackle"].includes(kind);
  const active = (kind, model) => kind && (requiresScript(kind) || model === "one" || model === "two");
  function hint(entry, model, path) {
    const kind = entry.technique;
    if (active(kind, model)) {
      const key = { none: "Fixed endpoints", player: "Forward from player", one: "Target point", two: "Source and target points" };
      if (path === "still" && hasPoints(model)) return `<b>${labels[kind]}</b> · Fixed endpoints. ${notes[kind]}`;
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
    if (technique === "shackle") return "player";
    return ["tether", "grapple"].includes(technique) ? "two" : requiresScript(technique) ? "one" : preview.body ? "player" : "none";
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
    } else if (kind === "converge") {
      if (ticks >= 32) return;
      for (const side of [-1, 1]) {
        for (const role of [0, 1, 2]) emit(a, { linked: 1, side, role, clock: ticks / 20, bearing, distance: h, dy });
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

  // Build backwards from the tip. Round outward into the source by less than
  // one texel so a change in range never stretches or rephases visible links.
  function layout(a, b, emit, life = 0.065, tilt = 0) {
    const x = b.x - a.x, y = b.y - a.y, z = b.z - a.z,
      h = Math.hypot(x, z),
      length = Math.hypot(h, y);
    if (length < 0.03 || length > 48 || !Number.isFinite(length)) return 0;
    const pixels = Math.ceil(length * 16 - 1e-9);
    // Tilt the strip around its own axis. Compensate roll to preserve both endpoints.
    const c = Math.cos(tilt), s = Math.sin(tilt);
    const nx = h ? (-z * c - x * y / length * s) / h : 0;
    const nz = h ? (x * c - z * y / length * s) / h : 1;
    const ny = h / length * s;
    const slope = Math.atan2(y, h * c) * 180 / Math.PI;
    for (let offset = 0; offset < pixels; offset += 96) {
      const span = Math.min(96, pixels - offset);
      const copies = Math.ceil(span / 12);
      const t = (offset + span / 2) / (16 * length);
      const at = { x: b.x - x * t, y: b.y - y * t, z: b.z - z * t };
      for (const side of [1, -1]) {
        const params = {
          width: span / 16,
          height: 7 / 16,
          copies,
          trim: copies * 12 - span,
          seconds: life,
          roll: side * slope,
          nx: side * nx, ny: side * ny,
          nz: side * nz,
          back: side < 0 ? 1 : 0,
        };
        emit(at, params);
      }
    }
    return Math.ceil(pixels / 12);
  }

  function createGrapple(system, MolangVariableMap, identifier) {
    const point = (a, b, t) => ({ x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t, z: a.z + (b.z - a.z) * t });
    const diff = (b, a) => ({ x: b.x - a.x, y: b.y - a.y, z: b.z - a.z });
    const norm = (v) => Math.hypot(v.x, v.y, v.z);

    // Keep the old fourth argument for callers that pass a custom lifetime.
    function fitChain(dimension, a, b, _previous = 0, life = 0.065) {
      return layout(
        a,
        b,
        (at, params) => {
          const vars = new MolangVariableMap();
          for (const [key, v] of Object.entries(params)) vars.setFloat("variable." + key, v);
          dimension.spawnParticle(identifier, at, vars);
        },
        life,
      );
    }

    // Supply an entity or a position. getStart can be replaced with a weapon socket.
    function grapple(
      source,
      target,
      {
        speed = 5.2,
        returnSpeed = 4,
        hold = 18,
        range = 12,
        followHit = true,
        getStart = (e) => e.getHeadLocation(),
        onStep = () => {},
      } = {},
    ) {
      if (!(speed > 0 && returnSpeed > 0 && range > 0 && range <= 32 && hold >= 0)) throw Error("Invalid flight settings");
      const D = source.dimension;
      let tip = getStart(source),
        state = "out",
        count = 0,
        elapsed = 0,
        wait = 0,
        hit,
        offset;
      function tick() {
        if (!source.isValid || source.dimension.id !== D.id || ++elapsed > 240) {
          stop();
          return;
        }
        const a = getStart(source);
        const move = (state === "return" ? returnSpeed : speed) / 20;
        if (state === "out") {
          const goal = target.getHeadLocation
            ? target.isValid && target.dimension.id === D.id
              ? target.getHeadLocation()
              : null
            : target;
          if (!goal) {
            state = "return";
            return;
          }
          const v = diff(goal, tip),
            dist = norm(v),
            step = Math.min(move, dist, Math.max(0, range - norm(diff(tip, a))));
          if (step < 0.001) {
            state = "hold";
            return;
          }
          const dir = { x: v.x / dist, y: v.y / dist, z: v.z / dist };
          const wall = D.getBlockFromRay(tip, dir, { maxDistance: step });
          const blockDist = wall
            ? norm(
                diff(
                  {
                    x: wall.block.x + wall.faceLocation.x,
                    y: wall.block.y + wall.faceLocation.y,
                    z: wall.block.z + wall.faceLocation.z,
                  },
                  tip,
                ),
              )
            : Infinity;
          const first = D.getEntitiesFromRay(tip, dir, { maxDistance: step })
            .filter((v) => v.entity.id !== source.id && v.distance <= step + 0.0001)
            .sort((l, r) => l.distance - r.distance)[0];
          const travel = Math.min(step, blockDist, first?.distance ?? Infinity);
          tip = point(tip, goal, travel / dist);
          if (first && first.distance <= blockDist) {
            hit = first.entity;
            offset = diff(tip, hit.location);
            state = "hold";
          } else if (wall || dist <= move + 1e-9 || norm(diff(tip, a)) >= range - 0.001) state = "hold";
        } else if (state === "hold") {
          if (hit && followHit) {
            if (hit.isValid && hit.dimension.id === D.id) {
              const p = hit.location;
              tip = { x: p.x + offset.x, y: p.y + offset.y, z: p.z + offset.z };
            } else state = "return";
          }
          if (++wait >= hold || norm(diff(tip, a)) > range + 1) state = "return";
        } else {
          const distance = norm(diff(a, tip));
          if (distance <= move + 1e-9) {
            stop();
            onStep({ state: "done", elapsed, a, tip: a, count: 0, hit: !!hit });
            return;
          }
          tip = point(tip, a, move / distance);
        }
        count = fitChain(D, a, tip, count);
        onStep({ elapsed, state, a, tip, count, hit: !!hit });
      }
      const id = system.runInterval(() => {
        try {
          tick();
        } catch (e) {
          stop();
          console.warn(String(e));
        }
      }, 1);
      function stop() {
        system.clearRun(id);
      }
      return stop;
    }
    return { fitChain, grapple };
  }

  // Both arms use the same progress and release tick, even if their lengths differ.
  // Coordinates are the source eye and the target feet. The event is world anchored.
  function shackleFrame(tick, flight, eye, feet, emit) {
    const hold = 68; // 2 ticks for the event, 64 for Chain Bind and 2 for the final frame.
    const reel = Math.max(6, Math.ceil(flight * 0.75));
    if (tick >= flight + hold + reel) return false;
    const progress = Math.min((tick + 1) / flight, 1, (flight + hold + reel - tick) / reel);
    const dx = feet.x - eye.x, dz = feet.z - eye.z, h = Math.hypot(dx, dz);
    const sx = h ? -dz / h : 1, sz = h ? dx / h : 0;
    for (const side of [-1, 1]) {
      const spread = side * Math.min(0.40, 0.24 + h * 0.12);
      const start = { x: eye.x + sx * spread, y: eye.y - 0.53, z: eye.z + sz * spread };
      const end = { x: feet.x + sx * side * 0.23, y: feet.y + 1.03 + side * 0.22, z: feet.z + sz * side * 0.23 };
      const tip = {};
      for (const key of ["x", "y", "z"]) tip[key] = start[key] + (end[key] - start[key]) * progress;
      layout(start, tip, emit, 0.065, -side * 0.58);
    }
    if (tick === flight - 1) emit(feet, { impact: 1 });
    return true;
  }

  const flightTicks = span => Math.max(5, Math.ceil(span * 20 / 7.5));
  function script(kind, id) {
    if (kind === "shackle") return `import { system, MolangVariableMap } from "@minecraft/server";

${layout}
${shackleFrame}
const flightTicks = ${flightTicks};

// Call once. The child event is fixed at the impact location and does not apply gameplay effects.
export function cast(source, target) {
  const dimension = source.dimension;
  let tick = 0, flight, pinned;
  function emit(at, values) {
    const map = new MolangVariableMap();
    for (const [key, value] of Object.entries(values)) map.setFloat("variable." + key, value);
    dimension.spawnParticle(${JSON.stringify(id)}, at, map);
  }
  const timer = system.runInterval(() => {
    try {
      if (!source.isValid || source.dimension.id !== dimension.id ||
          (!pinned && (!target.isValid || target.dimension.id !== dimension.id))) return cancel();
      const eye = source.getHeadLocation(), feet = pinned || target.location;
      if (!flight) {
        const span = Math.hypot(feet.x - eye.x, feet.y + 1 - eye.y, feet.z - eye.z);
        if (span > 32) return cancel();
        flight = flightTicks(span);
      }
      if (tick === flight - 1) pinned = { ...feet };
      if (!shackleFrame(tick++, flight, eye, pinned || feet, emit)) cancel();
    } catch (error) {
      cancel();
      console.warn(String(error));
    }
  }, 1);
  function cancel() { system.clearRun(timer); }
  return cancel;
}
`;
    if (kind === "grapple") return `import { system, MolangVariableMap } from "@minecraft/server";

${layout}
${createGrapple}

const { grapple, fitChain } = createGrapple(system, MolangVariableMap, ${JSON.stringify(id)});
export { grapple, grapple as cast, fitChain };
`;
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
    const duration = { tether: 80, coil: 14, siphon: 38, converge: 32 }[kind];
    const interval = ["tether", "coil", "siphon"].includes(kind) ? 2 : 1;
    pos = drive(kind, pos || point(source), point(target), emit, ticks);
    ticks += interval;
    if ((pos || duration) && ticks < (duration || 80)) timer = system.runTimeout(step, interval);
  }
  step();
  return cancel;
}
`;
  }

  // Local emitter coordinates. With one moving target the source stays fixed.
  function endpoints(model, span, time, period, kind, path = "wave") {
    const a = [-span / 2, 0, 0], b = [span / 2, 0, 0];
    if (model === "player") return [[0, 0, 0], [0, 0, span]];
    if (!hasPoints(model) || path === "still") return [a, b];
    const phase = 2 * Math.PI * time / period, wave = Math.sin(phase), cross = Math.sin(2 * phase);
    const scale = Math.min(span / 4, 1), pair = model === "two";
    if (path === "orbit") {
      if (pair) {
        const x = span / 2 * Math.cos(phase), z = span / 2 * wave;
        return [[-x, 0, -z], [x, 0, z]];
      }
      b[0] += scale * Math.cos(phase);
      b[2] = scale * wave;
    } else if (path === "pulse") {
      const amount = span * 0.32 * wave;
      if (pair) a[0] -= amount / 2;
      b[0] += pair ? amount / 2 : amount;
    } else if (path === "slide") {
      b[0] += scale * 0.6 * wave;
      b[2] += scale * 1.1 * wave;
      if (pair) {
        a[0] += scale * 0.6 * wave;
        a[2] += scale * 1.1 * wave;
      }
    } else {
      if (pair) {
        a[0] += scale * 0.55 * wave;
        a[1] = -scale * 0.56 * cross;
        a[2] = scale * 0.65 * cross;
      }
      b[0] -= scale * 0.5 * wave;
      b[1] = scale * 0.78 * wave;
      b[2] = -scale * 0.68 * cross;
      if (alternates(kind)) {
        const angle = 0.30 * Math.cos(phase / 2), pivot = pair ? 0 : -span / 2;
        for (const point of [a, b]) {
          const [x, , z] = point;
          point[0] = pivot + (x - pivot) * Math.cos(angle) - z * Math.sin(angle);
          point[2] = z * Math.cos(angle) + (x - pivot) * Math.sin(angle);
        }
      }
    }
    if (ground(kind) || kind === "chain") a[1] = b[1] = 0;
    return [a, b];
  }

  const alternates = kind => kind && !["shackle", "grapple", "pursuit", "tether", "siphon", "coil", "converge"].includes(kind);
  // A recording needs a whole number of casts AND point cycles at half-speed increments.
  function cycle(scene, { model, path, pointSpeed = 1 }) {
    const period = scene.preview.every;
    if (!hasPoints(model) || path === "still") return period;
    const turns = path === "wave" && alternates(scene.kind) ? 2 : 1;
    for (let n = 1; n <= 4; n++) if (Number.isInteger(n * pointSpeed / turns)) return n * period;
    return period;
  }

  class Link extends engine.Scene {
    constructor(file, preview, kind, model, span, { path = "wave", pointSpeed = 1, customRepeat = false, effects } = {}) {
      span = Math.min(maxSpan(kind), span);
      const width = Math.max(4, span + 2.6);
      const minPeriod = { shackle: 3.8 + flightTicks(span) * 1.75 / 20, grapple: span / 2 + 1.5, coil: 0.8, pursuit: span / 6 + 0.4, tracks: span / 0.43 * 0.25 + 1.35,
        siphon: 1.9, snapshot: 1.3, relay: 3 }[kind] || 0;
      const floor = kind === "shackle" ? 1.68 : ground(kind) ? 0 : 1.25;
      super(file, { ...preview, every: Math.ceil(Math.max(preview.every, customRepeat && kind !== "shackle" ? 0 : minPeriod) * 10 - 1e-8) / 10,
        width, floor, front: 0, height: Math.max(4, width * 0.68),
        focus: [0, 1.25, model === "player" ? span / 2 : 0] }, Math.random, effects);
      Object.assign(this, { file, kind, model, span, path, pointSpeed, phaseOffset: 0, next: Infinity, frame: 0 });
    }
    get previewStep() { return 1 / 60; }
    setPointSpeed(speed) {
      this.phaseOffset += this.time * (this.pointSpeed - speed);
      this.pointSpeed = speed;
    }
    points() {
      const pair = endpoints(this.model, this.span, this.time * this.pointSpeed + this.phaseOffset,
        this.preview.every, this.kind, this.path);
      if (this.pinned) pair[1] = this.pinned;
      return pair;
    }
    step(dt = this.previewStep) {
      const frame = this.frame++ % Math.max(6, Math.round(this.preview.every * 60));
      if (!frame) this.pinned = undefined;
      if (frame === 0 || (["shackle", "grapple", "converge"].includes(this.kind) && frame % 3 === 0) || (this.kind === "pursuit" && this.pos && frame % 3 === 0) ||
          (["tether", "coil", "siphon"].includes(this.kind) && frame % 6 === 0)) {
        const [a, b] = this.points();
        const emit = (origin, variables) => {
          const part = new engine.Scene(this.file, { ...this.preview, variables, every: 0 }, this.random, this.effects);
          Object.assign(part, { origin, depth: 1 });
          this.children.push(part);
        };
        if (this.kind === "shackle") {
          const tick = frame / 3, flight = flightTicks(this.span);
          if (tick === flight - 1) this.pinned = b;
          const eye = { x: a[0], y: a[1], z: a[2] };
          const feet = { x: b[0], y: b[1] - (this.model === "player" ? 1.68 : 1.03), z: b[2] };
          shackleFrame(tick, flight, eye, feet,
            ({ x, y, z }, vars) => emit([x, y, z], vars));
        } else if (this.kind === "grapple") {
          // Synthetic endpoints have no collision world. Finish the cast even on fast paths.
          const tick = frame / 3 + 1, arrival = Math.ceil(this.span * 20 / 5.2);
          const distance = tick <= arrival ? tick * 5.2 / 20
            : this.span - Math.max(0, tick - arrival - 18) * 4 / 20;
          const progress = Math.max(0, Math.min(1, distance / this.span));
          const vector = ([x, y, z]) => ({ x, y, z });
          const tip = a.map((v, i) => v + (b[i] - v) * progress);
          layout(vector(a), vector(tip),
            ({ x, y, z }, vars) => emit([x, y, z], vars));
        } else {
          this.pos = drive(this.kind, frame === 0 ? a : this.pos || a, b, emit, frame / 3);
        }
      }
      super.step(dt);
    }
  }

  // Ordinary recipes keep their authored coordinates relative to each preview locator.
  function compose(scene, model, { path = "orbit", pointSpeed = 1, opacity = 100 } = {}) {
    const linked = scene instanceof Link;
    const particles = scene.sprites(), preview = { ...scene.preview };
    const points = linked ? scene.points() : [];
    if (!linked && hasPoints(model)) {
      // Express ordinary locator paths in units of the recipe's preview width.
      const [a, b] = endpoints(model, 4, scene.time * pointSpeed, preview.every || 3, null, path);
      if (model === "two") {
        for (const point of [a, b]) points.push(point.map(v => v * preview.width * 0.12));
      } else {
        b[0] -= 2;
        points.push(b.map(v => v * preview.width * 0.18));
      }
    }
    const markers = [];
    const size = Math.min(0.22, preview.width * 0.045);
    // Ordinary player effects use foot-relative particles but head-relative locators.
    // Lift the whole low wave by its maximum excursion to avoid clipping or flattening it.
    const head = !linked && preview.body && model === "two";
    const excursion = !linked && path === "wave" ? preview.width * (model === "two" ? 0.12 : 0.18) * 0.78 : 0;
    // Both endpoints clear the floor, so the eye between them does too.
    const clearance = model === "two" ? 0.21 : size / 2 + 0.01;
    const base = Math.max(head ? 1.68 : preview.floor, excursion + clearance);
    const centers = points.map(([x, y, z]) => [x, y + base, z + (preview.front || 0)]);
    if (model === "two") {
      const [a, b] = centers;
      const delta = b.map((v, i) => v - a[i]);
      const distance = Math.hypot(...delta);
      const forward = distance > 1e-6 ? delta.map(v => v / distance) : [0, 0, 1];
      // Project all eight corners of the source cube onto the sight line.
      // The eye clears the foremost corner even when looking along a diagonal.
      const extent = size / 2 * forward.reduce((sum, v) => sum + Math.abs(v), 0);
      const advance = Math.max(extent + 0.015, Math.min(0.25, distance * 0.45));
      const eye = a.map((v, i) => v + forward[i] * advance);
      preview.sight = [eye, eye.map((v, i) => v + forward[i])];
    } else if (linked && model !== "player") {
      const [a, b] = points;
      preview.sight = [[a[0] - 0.4, a[1] + 1.68, a[2] + 0.22], [b[0], b[1] + 1.25, b[2]]];
    }
    if (hasPoints(model) && opacity > 0) {
      centers.forEach(([x, y, z], i) => {
        if (linked && model === "one" && i === 0) return;
        markers.push([x - size / 2, y - size / 2, size, size,
          i ? "#ffb454" : "#58d4ff", size, z]);
      });
    }
    return { markers, markerAlpha: opacity / 100, points, preview: !linked && points.length ? { ...preview, width: preview.width * 1.5 } : preview,
      particles: linked || !points.length ? particles : points.flatMap(offset => particles.map(p =>
        ({ ...p, position: p.position.map((v, i) => v + offset[i]) }))) };
  }

  return { models, paths, hasPoints, cycle, labels, maxSpan, requiresScript, active, hint, features, recommended, drive, script, endpoints, Link, compose };
})();
if (typeof module !== "undefined") module.exports = Rig;
