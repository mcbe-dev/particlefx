const Rig = (() => {
  const engine = typeof module === "undefined" ? Engine : require("./engine.js");
  const paths = ["wave", "orbit", "pulse", "slide", "still"];
  const hasPoints = model => model === "one" || model === "two";
  const models = ["none", "player", "one", "two"];
  const labels = {
    grapple: "Adaptive Chain", snapshot: "Snapshot Aim", pursuit: "Live Pursuit", tether: "Live Tether", coil: "Tiled Discharge",
    siphon: "Live Transfer", chain: "Tiled Chain", cross: "Radial Crop", fault: "Range Crop", tracks: "Step Spacing",
    path: "Snapshot Aim", relay: "Endpoint Relay", ground: "Ground Path", lane: "Range Crop",
  };
  const notes = {
    grapple: "Feeds fixed-size links from the source with the leading link locked to the tip. The preview latches onto the marker. In game the first entity or block stops the chain before it retracts.",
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
  const requiresScript = kind => ["snapshot", "pursuit", "tether", "grapple"].includes(kind);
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

  function createGrapple(system, MolangVariableMap, identifier) {
    const point = (a, b, t) => ({ x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t, z: a.z + (b.z - a.z) * t });
    const diff = (b, a) => ({ x: b.x - a.x, y: b.y - a.y, z: b.z - a.z });
    const norm = (v) => Math.hypot(v.x, v.y, v.z);

    // Build backwards from the tip. Round outward into the source by less than
    // one texel so a change in range never stretches or rephases visible links.
    function layout(a, b, emit, life = 0.065) {
      const { x, y, z } = diff(b, a),
        h = Math.hypot(x, z),
        length = Math.hypot(h, y);
      if (length < 0.03 || length > 48 || !Number.isFinite(length)) return 0;
      const pixels = Math.ceil(length * 16 - 1e-9);
      const slope = (Math.atan2(y, h) * 180) / Math.PI;
      for (let offset = 0; offset < pixels; offset += 96) {
        const span = Math.min(96, pixels - offset);
        const copies = Math.ceil(span / 12);
        const at = point(b, a, (offset + span / 2) / (16 * length));
        for (const side of [1, -1]) {
          const params = {
            width: span / 16,
            height: 7 / 16,
            copies,
            trim: copies * 12 - span,
            seconds: life,
            roll: side * slope,
            nx: h ? (-side * z) / h : 0,
            nz: h ? (side * x) / h : side,
            back: side < 0 ? 1 : 0,
          };
          emit(at, params);
        }
      }
      return Math.ceil(pixels / 12);
    }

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
    return { layout, fitChain, grapple };
  }

  const chain = createGrapple();
  function script(kind, id) {
    if (kind === "grapple") return `import { system, MolangVariableMap } from "@minecraft/server";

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

  const alternates = kind => kind && !["grapple", "pursuit", "tether", "siphon", "coil"].includes(kind);
  // A recording needs a whole number of casts AND point cycles at half-speed increments.
  function cycle(scene, { model, path, pointSpeed = 1 }) {
    const period = scene.preview.every;
    if (!hasPoints(model) || path === "still") return period;
    const turns = path === "wave" && alternates(scene.kind) ? 2 : 1;
    for (let n = 1; n <= 4; n++) if (Number.isInteger(n * pointSpeed / turns)) return n * period;
    return period;
  }

  class Link extends engine.Scene {
    constructor(file, preview, kind, model, span, { path = "wave", pointSpeed = 1, customRepeat = false } = {}) {
      span = Math.min(maxSpan(kind), span);
      const width = Math.max(4, span + 2.6);
      const minPeriod = { grapple: span / 2 + 1.5, coil: 0.8, pursuit: span / 6 + 0.4, tracks: span / 0.43 * 0.25 + 1.35,
        siphon: 1.9, snapshot: 1.3, relay: 3 }[kind] || 0;
      const floor = ground(kind) ? 0 : 1.25;
      super(file, { ...preview, every: Math.ceil(Math.max(preview.every, customRepeat ? 0 : minPeriod) * 10 - 1e-8) / 10,
        width, floor, front: 0, height: Math.max(4, width * 0.68),
        focus: [0, 1.25, model === "player" ? span / 2 : 0] });
      Object.assign(this, { file, kind, model, span, path, pointSpeed, phaseOffset: 0, next: Infinity, frame: 0 });
    }
    get previewStep() { return 1 / 60; }
    setPointSpeed(speed) {
      this.phaseOffset += this.time * (this.pointSpeed - speed);
      this.pointSpeed = speed;
    }
    points() {
      return endpoints(this.model, this.span, this.time * this.pointSpeed + this.phaseOffset,
        this.preview.every, this.kind, this.path);
    }
    step(dt = this.previewStep) {
      const frame = this.frame++ % Math.max(6, Math.round(this.preview.every * 60));
      if (frame === 0 || (this.kind === "grapple" && frame % 3 === 0) || (this.kind === "pursuit" && this.pos && frame % 3 === 0) ||
          (["tether", "coil", "siphon"].includes(this.kind) && frame % 6 === 0)) {
        const [a, b] = this.points();
        const emit = (origin, variables) => {
          const part = new engine.Scene(this.file, { ...this.preview, variables, every: 0 });
          Object.assign(part, { origin, depth: 1 });
          this.children.push(part);
        };
        if (this.kind === "grapple") {
          // Synthetic endpoints have no collision world. Finish the cast even on fast paths.
          const tick = frame / 3 + 1, arrival = Math.ceil(this.span * 20 / 5.2);
          const distance = tick <= arrival ? tick * 5.2 / 20
            : this.span - Math.max(0, tick - arrival - 18) * 4 / 20;
          const progress = Math.max(0, Math.min(1, distance / this.span));
          const vector = ([x, y, z]) => ({ x, y, z });
          const tip = a.map((v, i) => v + (b[i] - v) * progress);
          chain.layout(vector(a), vector(tip),
            ({ x, y, z }, vars) => emit([x, y, z], vars));
        } else {
          this.pos = drive(this.kind, frame === 0 ? a : this.pos || a, b, emit, frame / 3);
        }
      }
      super.step(dt);
    }
  }

  // Only the first-person quadrant consumes sight. Keep midpoint-authored
  // coordinates intact for exterior views, thumbnails and resource packs.
  function alongPath(a, b, back, aimHeight, shoulder = 0) {
    const dx = b[0] - a[0], dz = b[2] - a[2], length = Math.hypot(dx, dz) || 1;
    const x = dx / length, z = dz / length;
    return [[a[0] - back * x - shoulder * z, a[1] + 1.68, a[2] - back * z + shoulder * x],
      [b[0], b[1] + aimHeight, b[2]]];
  }

  function casterSight({ name, preview: { front = 0, floor, width, body } }) {
    const ahead = (distance, height) => [[0, 1.68, front - distance], [0, height, front]];
    const east = (start, end, height, back = 0.7) => alongPath([start, 0, 0], [end, 0, 0], back, height);
    switch (name) {
      case "sonic_pulse": {
        const angle = 24 * Math.PI / 180;
        const edge = d => [d * Math.cos(angle), 0, d * Math.sin(angle)];
        return alongPath(edge(-1.8), edge(1.8), 0.8, 1.15);
      }
      case "life_siphon": return alongPath([1.35, 0, 0], [-1.4, 0, 0], 1.25, 1.06, 0.58);
      case "ember_rush": return east(-1.5, 1.5, 0, 1.1);
      case "venom_lob": return east(-1.67, 0.91, 0.88, 1);
      case "arc_chain": return alongPath([-1.56, 0, -0.9], [1.56, 0, -0.9], 0.85, 1.15, -0.32);
      case "basalt_rift": return east(-1.2, 1.2, 0.45, 1.25);
      case "spirit_tracks": return east(-1.1, 0.35, 0, 1.45);
      case "lucky_tumble": return east(-1.2, 1.2, 0, 1.65);
      case "zenith_lance": case "zenith_trident":
        return [[0, 1.68, front - 1.8], [0, 0.85, front + 8]];
      case "hammer_quake": case "axe_cleave": return [[0, 1.68, 0], [0, 0.5, 1.7]];
      case "magma_fault": case "zenith_pulse": return [[0, 1.68, 0], [0, 0.25, 2.8]];
      case "lance_drive": case "dragon_breath": case "thunder_skewer":
      case "gale_cut": case "meridian_sabre": case "cinder_riposte":
        return [[0, 1.68, 0], [0, 1.25, 2]];
      case "chain_bind": case "glacier_lock": case "lotus_refuge": case "sunward":
      case "soul_convoy": case "spell_archive": case "night_flock":
        return [[0, 1.68, 0], [0, 0.8, 0.95]];
      case "effect_drunk": case "effect_stun": return [[0, 1.68, 0], [0, 2.2, 0.55]];
      case "effect_blindness": case "effect_night_vision": case "effect_water_breathing":
        return undefined;
      case "lightning_hit": return ahead(2.2, 1.35);
      case "mana_gather": case "parry_flash": return ahead(1.25, 1.1);
      case "crystal_relay": case "crystal_relay_cube":
        return [[-2.5, 1.68, -1.45], [0, 0.94, 0]];
      case "coil_arc": return [[-0.55, 1.68, -1.05], [0, floor, 0]];
      case "nitro_jet": case "ignition_pop": case "axle_sparks":
        return [[1.1, 1.68, front + 1.15], [0, floor, front - 0.65]];
    }
    // Look down from the player's eye to see particles circling the torso or feet.
    if (/^(effect|simple)_/.test(name)) {
      const low = /_(speed|slowness|jump_boost|infested|oozing|slow_falling)/.test(name);
      return [[0, 1.68, 0], [0, low ? 0.35 : 1, 0.57]];
    }
    // Other weapon swings already use the player's feet and +Z.
    if (body) return undefined;
    // Observe world-space cues from standing height at interaction distance.
    const groundCue = ["build_stamp", "tire_scuff", "heel_dust", "puddle_step", "surfacing_rings",
      "water_skip", "heavy_landing", "spike_trap", "wing_litter", "healing_field", "vigil_cross"];
    const height = groundCue.includes(name) ? 0.1 : Math.max(0.5, Math.min(1.4, floor + width * 0.24));
    return ahead(Math.max(1.25, width * 0.86), height);
  }

  function linkedSight(kind, [a, b]) {
    if (kind === "siphon") return alongPath(b, a, 1.25, 1.1, 0.58);
    if (kind === "relay" || kind === "coil") return alongPath(a, b, 1.2, 0.75, -1.1);
    if (kind === "lane") return alongPath(a, b, 1.8, 0.85);
    if (ground(kind)) return alongPath(a, b, 1.2, 0.15);
    return alongPath(a, b, 0.65, 1.25, 0.2);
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
    if (linked && model !== "player") preview.sight = linkedSight(scene.kind, points);
    if (hasPoints(model) && opacity > 0) {
      const size = Math.min(0.22, preview.width * 0.045);
      points.forEach(([x, y, z], i) => {
        if (linked && model === "one" && i === 0) return;
        markers.push([x - size / 2, y + preview.floor - size / 2, size, size,
          i ? "#ffb454" : "#58d4ff", size, z + (preview.front || 0)]);
      });
    }
    return { markers, markerAlpha: opacity / 100, points, preview: !linked && points.length ? { ...preview, width: preview.width * 1.5 } : preview,
      particles: linked || !points.length ? particles : points.flatMap(offset => particles.map(p =>
        ({ ...p, position: p.position.map((v, i) => v + offset[i]) }))) };
  }

  return { models, paths, hasPoints, cycle, labels, maxSpan, requiresScript, active, hint, features, recommended, drive, script, endpoints, casterSight, Link, compose };
})();
if (typeof module !== "undefined") module.exports = Rig;
