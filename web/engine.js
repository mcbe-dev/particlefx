const Engine = (() => {
  const TICK = 1 / 30;
  const RAD = Math.PI / 180;
  const ALIASES = { v: "variable", t: "temp", q: "query", c: "context" };
  const FUNCTIONS = {
    abs: Math.abs, ceil: Math.ceil, exp: Math.exp, floor: Math.floor, ln: Math.log, max: Math.max, min: Math.min,
    pow: Math.pow, sqrt: Math.sqrt, trunc: Math.trunc,
    clamp: (x, low, high) => Math.max(low, Math.min(high, x)),
    cos: (x) => Math.cos(x * RAD),
    sin: (x) => Math.sin(x * RAD),
    inverse_lerp: (a, b, x) => (x - a) / (b - a),
    lerp: (a, b, t) => a + (b - a) * t,
    mod: (a, b) => a % b,
    round: (x) => Math.floor(x + 0.5),
  };
  const OPERATORS = {
    "+": (a, b) => a + b, "-": (a, b) => a - b, "*": (a, b) => a * b, "/": (a, b) => a / (b || Infinity),
    "<": (a, b) => +(a < b), ">": (a, b) => +(a > b), "<=": (a, b) => +(a <= b), ">=": (a, b) => +(a >= b),
    "==": (a, b) => +(a === b), "!=": (a, b) => +(a !== b),
    "&&": (a, b) => +(!!a && !!b), "||": (a, b) => +(!!a || !!b),
  };
  const LEVELS = [["||"], ["&&"], ["<", ">", "<=", ">=", "==", "!="], ["+", "-"], ["*", "/"]];
  const TOKEN = /\s*(?:(\d+\.?\d*(?:e[+-]?\d+)?|\.\d+)f?|([a-z_][\w.]*)|(\?\?|&&|\|\||[<>=!]=|[-+*/(){}?:;,<>=!]))/y;

  class Leave {
    constructor(value) { this.value = value; }
  }

  function tokenize(source) {
    const text = source.toLowerCase().trimEnd(), tokens = [];
    TOKEN.lastIndex = 0;
    while (TOKEN.lastIndex < text.length) {
      const match = TOKEN.exec(text);
      if (!match) throw new Error(`Cannot read expression: ${source}`);
      const [, number, name, symbol] = match;
      if (number) tokens.push(parseFloat(number));
      else if (name) {
        const [head, ...tail] = name.split(".");
        tokens.push(tail.length ? `${ALIASES[head] || head}.${tail.join(".")}` : head);
      } else tokens.push(symbol);
    }
    return tokens;
  }

  function parse(source) {
    const tokens = tokenize(source);
    let at = 0;
    const accept = (...symbols) => (at < tokens.length && symbols.includes(tokens[at]) ? tokens[at++] : null);
    const take = (symbol) => {
      if (tokens[at] !== symbol) throw new Error(`Expected ${symbol} in ${source}`);
      at++;
    };

    function binary(level) {
      if (level === LEVELS.length) return unary();
      let left = binary(level + 1), symbol;
      while ((symbol = accept(...LEVELS[level]))) {
        const apply = OPERATORS[symbol], a = left, b = binary(level + 1);
        left = (env) => apply(a(env), b(env));
      }
      return left;
    }
    function coalesce() {
      let left = binary(0);
      while (accept("??")) {
        const a = left, b = binary(0);
        left = (env) => { try { return a(env); } catch { return b(env); } };
      }
      return left;
    }
    function ternary() {
      const condition = coalesce();
      if (!accept("?")) return condition;
      const yes = ternary(), no = accept(":") ? ternary() : () => 0;
      return (env) => (condition(env) ? yes(env) : no(env));
    }
    let finalReturn = false;
    function statement(topLevel = false) {
      if (accept("return")) {
        const value = ternary();
        // Compiled billboard scalars end in a return on every frame.
        if (topLevel && (at === tokens.length || (at === tokens.length - 1 && tokens[at] === ";"))) {
          finalReturn = true;
          return value;
        }
        return (env) => { throw new Leave(value(env)); };
      }
      if (tokens[at + 1] === "=") {
        const name = tokens[at];
        at += 2;
        const value = ternary();
        return (env) => {
          const target = name.startsWith("temp.") ? env.temps : env.updateTarget || env.values;
          target[name] = value(env);
          return 0;
        };
      }
      return ternary();
    }
    function statements(end) {
      const parsed = [];
      while (at < tokens.length && tokens[at] !== end) {
        if (accept(";")) continue;
        parsed.push(statement(end === undefined));
        if (at < tokens.length && tokens[at] !== end) take(";");
      }
      return (env) => parsed.reduce((_, run) => run(env), 0);
    }
    function unary() {
      if (accept("-")) { const value = unary(); return (env) => -value(env); }
      if (accept("!")) { const value = unary(); return (env) => +!value(env); }
      return atom();
    }
    function atom() {
      const token = tokens[at++];
      if (typeof token === "number") return () => token;
      if (token === "(") { const value = statement(); take(")"); return value; }
      if (token === "{") { const body = statements("}"); take("}"); return body; }
      if (token === "true" || token === "false") return () => +(token === "true");
      if (token && token.startsWith("math.")) return call(token.slice(5));
      if (!token || !/^[a-z]/.test(token)) throw new Error(`Unexpected ${token} in ${source}`);
      return (env) => env.get(token);
    }
    function call(name) {
      if (name === "pi") return () => Math.PI;
      take("(");
      const args = [ternary()];
      while (accept(",")) args.push(ternary());
      take(")");
      const [low, high] = args;
      if (name === "random") return (env) => low(env) + (high(env) - low(env)) * env.random();
      if (name === "random_integer") {
        return (env) => {
          const from = Math.trunc(low(env)), to = Math.trunc(high(env));
          return from + Math.floor(env.random() * (to - from + 1));
        };
      }
      const apply = FUNCTIONS[name];
      if (!apply) throw new Error(`math.${name} is not supported`);
      return (env) => apply(...args.map((argument) => argument(env)));
    }

    const complex = tokens.includes(";") || tokens.includes("="), body = statements(undefined);
    return (env) => {
      try {
        const value = body(env);
        return complex && !finalReturn ? 0 : value;
      } catch (error) {
        if (error instanceof Leave) return error.value;
        throw error;
      }
    };
  }

  const cache = new Map();
  function evaluate(value, env) {
    if (typeof value !== "string" && typeof value !== "object") return +value;
    const source = typeof value === "object" ? value.expression : value;
    if (!cache.has(source)) {
      const run = parse(source);
      cache.set(source, /\b(?:t|temp)\./i.test(source) ? (scope) => withTemps(run, scope) : run);
    }
    return +cache.get(source)(env);
  }

  function withTemps(run, env) {
    const previous = env.temps;
    env.temps = {};
    try { return run(env); }
    finally { env.temps = previous; }
  }

  class Env {
    constructor(random, curves, parent) {
      Object.assign(this, { random, curves, parent, values: {} });
    }
    update(expression) {
      // Bedrock can expose the last particle's writes at billboard evaluation.
      // Built-in age, lifetime and random values still belong to each particle.
      this.updateTarget = this.parent.values;
      try { evaluate(expression, this); }
      finally { this.updateTarget = null; }
    }
    get(name) {
      if (name.startsWith("temp.")) {
        if (this.temps && name in this.temps) return this.temps[name];
        throw new Error(`${name} is not set`);
      }
      if (name in this.values) return this.values[name];
      if (name in this.curves) return this.curves[name](this);
      if (this.parent) return this.parent.get(name);
      throw new Error(`${name} is not set`);
    }
  }

  function curve(spec) {
    return (env) => {
      const span = evaluate(spec.horizontal_range ?? 1, env) || 1;
      const t = Math.max(0, Math.min(1, evaluate(spec.input, env) / span));
      const points = spec.nodes.map((node) => evaluate(node, env));
      if (spec.type === "bezier") {
        const [a, b, c, d] = points, u = 1 - t;
        return a * u ** 3 + 3 * b * t * u * u + 3 * c * t * t * u + d * t ** 3;
      }
      if (spec.type === "catmull_rom") {
        const position = t * (points.length - 3), index = Math.min(Math.trunc(position), points.length - 4);
        const f = position - index, [a, b, c, d] = points.slice(index, index + 4);
        return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3);
      }
      const position = t * (points.length - 1), index = Math.min(Math.trunc(position), points.length - 2);
      return points[index] + (points[index + 1] - points[index]) * (position - index);
    };
  }

  class Scene {
    constructor(file, preview, random = Math.random, effects = new Map()) {
      const effect = file.particle_effect;
      this.events = effect.events || {};
      this.effects = effects;
      this.children = [];
      this.origin = [0, 0, 0];
      this.depth = 0;
      this.parts = Object.fromEntries(Object.entries(effect.components).map(([key, value]) => [key.replace("minecraft:", ""), value]));
      // Some effects encode the birth time in the remaining lifetime, then
      // recover it to select a stroke, sprite or side of a pair.
      this.indexedBirths = /\b(?:v|variable)\.emitter_age\b/i.test(this.parts.particle_lifetime_expression?.max_lifetime)
        && /\b(?:v|variable)\.particle_lifetime\b/i.test(this.parts.particle_initialization?.per_update_expression);
      this.curves = Object.fromEntries(Object.entries(effect.curves || {}).map(([key, spec]) =>
        [`variable.${key.split(".").slice(1).join(".").toLowerCase()}`, curve(spec)]));
      Object.assign(this, { preview, random, owed: 0, time: 0, next: 0, particles: [], emitters: [] });
    }
    // Keep particle and emitter clocks at the displayed frame while recording independently.
    fork() {
      const copy = Object.assign(Object.create(Object.getPrototypeOf(this)), this);
      const environments = new Map();
      function clone(env) {
        if (!env) return;
        if (!environments.has(env)) {
          const result = new Env(env.random, env.curves, clone(env.parent));
          result.values = { ...env.values };
          environments.set(env, result);
        }
        return environments.get(env);
      }
      copy.emitters = this.emitters.map((e) => ({ ...e, env: clone(e.env) }));
      copy.children = this.children.map((child) => child.fork());
      copy.particles = this.particles.map((p) => ({
        ...p, env: clone(p.env), position: p.position.slice(), velocity: p.velocity.slice(),
      }));
      return copy;
    }
    part(name) { return this.parts[name] || {}; }
    vector(expressions, env) { return expressions.map((expression) => evaluate(expression, env)); }
    between(low, high) { return low + (high - low) * this.random(); }

    // A new emitter inherits the event position, not the caller's MoLang variables.
    fire(names, env, position = [0, 0, 0]) {
      for (const name of Array.isArray(names) ? names : [names]) {
        const node = this.events[name];
        if (!node) continue;
        const run = (action) => {
          for (const part of action.sequence || []) run(part);
          if (action.expression) evaluate(action.expression, env);
          const spawn = action.particle_effect;
          if (!spawn || spawn.type !== "emitter" || this.depth >= 8) return;
          const entry = this.effects.get(spawn.effect);
          if (!entry || this.children.length >= 512) return;
          const child = new Scene(entry.file, { ...this.preview, burst: 1, every: 0, variables: {} }, this.random, this.effects);
          child.origin = position.map((v, i) => v + this.origin[i]);
          child.budget = this.budget;
          this.consume(1);
          child.depth = this.depth + 1;
          child.offset = entry.offset;
          child.next = Infinity;
          child.startEmitter(spawn.pre_effect_expression);
          this.children.push(child);
        };
        run(node);
      }
    }

    timeline(events, before, after, env, position) {
      if (!events?.timeline) return;
      for (const [time, names] of Object.entries(events.timeline)) {
        if (+time > before + 1e-9 && +time <= after + 1e-9) this.fire(names, env, position);
      }
    }

    // Flatten only at draw time. Keep simulation positions local and source UVs intact.
    sprites(out = []) {
      for (const p of this.particles) {
        if (!this.depth) out.push(p);
        else {
          const rect = p.rect.slice();
          rect[1] += this.offset || 0;
          out.push({ ...p, rect, position: p.position.map((v, i) => v + this.origin[i]) });
        }
      }
      for (const child of this.children) child.sprites(out);
      return out;
    }

    startEmitter(pre) {
      const env = new Env(this.random, this.curves);
      for (let i = 1; i < 5; i++) env.values[`variable.emitter_random_${i}`] = this.random();
      env.values["variable.emitter_age"] = 0;
      for (const [name, value] of Object.entries(this.preview.variables || {})) env.values[`variable.${name}`] = evaluate(value, env);
      if (pre) evaluate(pre, env);
      const creation = this.part("emitter_initialization").creation_expression;
      if (creation) evaluate(creation, env);
      this.emitters.push({ env, carried: 0 });
      const events = this.parts.emitter_lifetime_events;
      if (events) {
        this.fire(events.creation_event, env);
        this.timeline(events, -1, 0, env);
      }
      this.emitInstant(env);
      if (this.parts.emitter_rate_manual) this.spawn(env);
    }

    direction() {
      const z = this.between(-1, 1), angle = this.between(0, 2 * Math.PI), ring = Math.sqrt(1 - z * z);
      return [ring * Math.cos(angle), z, ring * Math.sin(angle)];
    }

    place(env) {
      const name = Object.keys(this.parts).find((key) => key.startsWith("emitter_shape_"));
      const spec = name ? this.parts[name] : {}, surface = spec.surface_only;
      let position = [0, 0, 0], heading;
      if (name === "emitter_shape_sphere") {
        const radius = evaluate(spec.radius ?? 1, env) * (surface ? 1 : Math.cbrt(this.random()));
        position = this.direction().map((axis) => axis * radius);
      } else if (name === "emitter_shape_box" || name === "emitter_shape_entity_aabb") {
        const half = this.vector(spec.half_dimensions || [0.5, 1, 0.5], env);
        position = half.map((h) => this.between(-h, h));
        if (surface) {
          const axis = Math.floor(this.random() * 3);
          position[axis] = half[axis] * (this.random() < 0.5 ? -1 : 1);
        }
      } else if (name === "emitter_shape_disc") {
        const radius = evaluate(spec.radius ?? 1, env) * (surface ? 1 : Math.sqrt(this.random()));
        const angle = this.between(0, 2 * Math.PI);
        position = [radius * Math.cos(angle), 0, radius * Math.sin(angle)];
      }
      const aim = spec.direction || "outwards";
      if (typeof aim === "string") {
        const length = Math.hypot(...position);
        heading = length > 1e-9 ? position.map((axis) => axis / length) : this.direction();
        if (aim === "inwards") heading = heading.map((axis) => -axis);
      } else {
        heading = this.vector(aim, env);
        const length = Math.hypot(...heading);
        heading = heading.map((axis) => (length > 1e-9 ? axis / length : 0));
      }
      const offset = this.vector(spec.offset || [0, 0, 0], env);
      return [position.map((axis, i) => axis + offset[i]), heading];
    }

    spawn(parent) {
      const env = new Env(this.random, this.curves, parent);
      for (let i = 1; i < 5; i++) env.values[`variable.particle_random_${i}`] = this.random();
      env.values["variable.particle_age"] = 0;
      const lifetime = evaluate(this.part("particle_lifetime_expression").max_lifetime ?? 1, env);
      env.values["variable.particle_lifetime"] = lifetime;
      const setup = this.part("particle_initialization").per_update_expression;
      if (setup) env.update(setup);
      const [position, heading] = this.place(env), speed = this.parts.particle_initial_speed ?? 0;
      let velocity;
      if (Array.isArray(speed)) velocity = this.vector(speed, env);
      else {
        const pace = evaluate(speed, env);
        velocity = heading.map((axis) => axis * pace);
      }
      const spin = this.part("particle_initial_spin");
      const particle = { env, lifetime, position, velocity, age: 0, rotation: evaluate(spin.rotation ?? 0, env), spin: evaluate(spin.rotation_rate ?? 0, env) };
      this.look(particle);
      this.particles.push(particle);
      const events = this.parts.particle_lifetime_events;
      if (events) {
        this.fire(events.creation_event, env, position);
        this.timeline(events, -1, 0, env, position);
      }
    }

    // Keep indexed births on the same clock as directed meshes. A slow
    // display frame can otherwise skip whole slots in a camera-facing effect.
    get previewStep() {
      if (this.parts.particle_lifetime_events || this.parts.emitter_lifetime_events) return 1 / 60;
      if (!this.parts.emitter_rate_steady) return TICK;
      return this.indexedBirths || this.parts.particle_appearance_billboard?.facing_camera_mode === "direction_z" ? 1 / 60 : 0;
    }

    advance(elapsed) {
      if (!(elapsed > 0) || !Number.isFinite(elapsed)) return false;
      const dt = this.previewStep;
      if (!dt) {
        this.step(elapsed);
        return true;
      }
      this.owed += elapsed;
      if (this.owed < dt) return false;
      for (; this.owed >= dt; this.owed -= dt) this.step(dt);
      return true;
    }

    step(dt = TICK) {
      if (!(dt > 0) || !Number.isFinite(dt)) return;
      if (this.children.length) this.children = this.children.filter((child) => {
        child.step(dt);
        return child.emitters.length || child.particles.length || child.children.length;
      });
      while (this.time + 1e-9 >= this.next) {
        for (let i = 0; i < (this.preview.burst || 1); i++) this.startEmitter();
        this.next = this.preview.every ? this.next + this.preview.every : Infinity;
      }
      this.emitters = this.emitters.filter((emitter) => {
        const alive = this.runEmitter(emitter, dt);
        if (!alive && this.parts.emitter_lifetime_events) this.fire(this.parts.emitter_lifetime_events.expiration_event, emitter.env);
        return alive;
      });
      this.particles = this.particles.filter((particle) => {
        const alive = this.move(particle, dt);
        const events = this.parts.particle_lifetime_events;
        if (events) {
          this.timeline(events, particle.age - dt, Math.min(particle.age, particle.lifetime), particle.env, particle.position);
          if (!alive) this.fire(events.expiration_event, particle.env, particle.position);
        }
        return alive;
      });
      for (const particle of this.particles) this.look(particle);
      this.time += dt;
    }

    consume(count) {
      if (!this.budget) return;
      if (!Number.isFinite(count) || count > this.budget.remaining) throw Error("External emission budget exceeded");
      this.budget.remaining -= Math.max(0, count);
    }

    runEmitter(emitter, dt) {
      const { env } = emitter, once = this.parts.emitter_lifetime_once, looping = this.parts.emitter_lifetime_looping;
      env.values["variable.emitter_age"] += dt;
      const update = this.part("emitter_initialization").per_update_expression;
      if (update) evaluate(update, env);
      let age = env.values["variable.emitter_age"];
      const life = this.part("emitter_lifetime_expression");
      const end = once ? evaluate(once.active_time ?? 10, env) : Infinity;
      this.timeline(this.parts.emitter_lifetime_events, age - dt, Math.min(age, end), env);
      if (age > end) return false;
      if (evaluate(life.expiration_expression ?? 0, env)) return false;
      if (looping) {
        const active = evaluate(looping.active_time ?? 10, env);
        if (age > active + evaluate(looping.sleep_time ?? 0, env)) {
          env.values["variable.emitter_age"] = age = 0;
          this.emitInstant(env);
        }
        if (age > active) return true;
      }
      if (!evaluate(life.activation_expression ?? 1, env)) return true;
      const steady = this.parts.emitter_rate_steady;
      if (steady) {
        // A frame can emit several particles. They read the same emitter_age.
        emitter.carried += evaluate(steady.spawn_rate ?? 1, env) * dt;
        const limit = evaluate(steady.max_particles ?? 50, env);
        if (this.budget) this.consume(Math.floor(emitter.carried));
        while (emitter.carried >= 1) {
          emitter.carried -= 1;
          if (this.particles.length < limit) this.spawn(env);
        }
      }
      return true;
    }

    emitInstant(env) {
      const instant = this.parts.emitter_rate_instant;
      if (!instant) return;
      const count = Math.trunc(evaluate(instant.num_particles ?? 10, env));
      this.consume(count);
      for (let i = count; i > 0; i--) this.spawn(env);
    }

    move(particle, dt) {
      const { env } = particle;
      particle.age += dt;
      env.values["variable.particle_age"] = particle.age;
      if (particle.age > particle.lifetime) return false;
      const update = this.part("particle_initialization").per_update_expression;
      if (update) env.update(update);
      const expiration = this.part("particle_lifetime_expression").expiration_expression;
      if (expiration && evaluate(expiration, env)) return false;
      const dynamic = this.part("particle_motion_dynamic"), parametric = this.part("particle_motion_parametric");
      if (parametric.relative_position) particle.position = this.vector(parametric.relative_position, env);
      else {
        const drag = evaluate(dynamic.linear_drag_coefficient ?? 0, env);
        const push = this.vector(dynamic.linear_acceleration || [0, 0, 0], env);
        particle.velocity = particle.velocity.map((v, i) => v + (push[i] - drag * v) * dt);
        particle.position = particle.position.map((p, i) => p + particle.velocity[i] * dt);
      }
      if (parametric.rotation !== undefined) particle.rotation = evaluate(parametric.rotation, env);
      else {
        const drag = evaluate(dynamic.rotation_drag_coefficient ?? 0, env);
        particle.spin += (evaluate(dynamic.rotation_acceleration ?? 0, env) - drag * particle.spin) * dt;
        particle.rotation += particle.spin * dt;
      }
      if (!this.collide(particle, dt)) return false;
      return true;
    }

    collide(particle, dt) {
      const spec = this.parts.particle_motion_collision, floor = -this.preview.floor;
      if (!spec || !evaluate(spec.enabled ?? 1, particle.env)) return true;
      const radius = Math.max(spec.collision_radius || 0, 1e-4);
      if (particle.position[1] - radius > floor) return true;
      if (spec.expire_on_contact) return false;
      particle.position[1] = floor + radius;
      const slow = evaluate(spec.collision_drag ?? 0, particle.env) * dt, [x, y, z] = particle.velocity;
      const brake = (v) => Math.sign(v) * Math.max(Math.abs(v) - slow, 0);
      particle.velocity = [brake(x), Math.abs(y) * (spec.coefficient_of_restitution || 0), brake(z)];
      return true;
    }

    look(particle) {
      const { env } = particle, billboard = this.part("particle_appearance_billboard"), uv = billboard.uv || {}, book = uv.flipbook;
      const render = this.part("particle_initialization").per_render_expression;
      if (render) evaluate(render, env);
      particle.size = this.vector(billboard.size, env).map((axis) => Math.max(0, axis));
      if (billboard.facing_camera_mode === "direction_z" && billboard.direction?.mode === "custom") {
        const normal = this.vector(billboard.direction.custom_direction, env);
        // Windows Bedrock reverses exactly axial Y normals, but not tilted faces.
        if (normal[0] === 0 && normal[2] === 0) normal[1] *= -1;
        particle.normal = Math.hypot(...normal) > 0 ? normal : null;
      }
      if (book) {
        const count = Math.max(1, Math.trunc(evaluate(book.max_frame ?? 1, env)));
        const rate = book.stretch_to_lifetime ? count / particle.lifetime : book.frames_per_second ?? 8;
        const frame = Math.trunc(particle.age * rate + 1e-6);
        particle.frame = book.loop ? frame % count : Math.min(frame, count - 1);
        const [u, v] = this.vector(book.base_UV, env), [du, dv] = book.step_UV || [0, 0];
        particle.rect = [u + du * particle.frame, v + dv * particle.frame, ...(book.size_UV || uv.uv_size || [1, 1])];
      } else {
        particle.frame = 0;
        particle.rect = [...this.vector(uv.uv || [0, 0], env), ...this.vector(uv.uv_size || [1, 1], env)];
      }
      particle.color = this.tint(env);
    }

    tint(env) {
      const spec = this.part("particle_appearance_tinting").color;
      if (!spec) return [1, 1, 1, 1];
      let color;
      if (spec.gradient) {
        const list = Array.isArray(spec.gradient) ? spec.gradient.map((stop, i, all) => [i / Math.max(1, all.length - 1), stop]) : Object.entries(spec.gradient);
        const stops = list.map(([at, stop]) => [+at, this.channels(stop, env)]).sort((a, b) => a[0] - b[0]);
        const at = evaluate(spec.interpolant ?? 0, env);
        const low = stops.filter((stop) => stop[0] <= at).pop() || stops[0], high = stops.find((stop) => stop[0] > at) || low;
        const mix = high[0] > low[0] ? (at - low[0]) / (high[0] - low[0]) : 0;
        color = low[1].map((channel, i) => channel + (high[1][i] - channel) * mix);
      } else color = this.channels(spec, env);
      return color.map((channel) => Math.max(0, Math.min(1, channel)));
    }

    channels(color, env) {
      if (typeof color === "string") {
        const values = color.replace("#", "").match(/../g).map((pair) => parseInt(pair, 16) / 255);
        return values.length === 4 ? [...values.slice(1), values[0]] : [...values, 1];
      }
      const values = this.vector(color, env);
      return values.length === 4 ? values : [...values, 1];
    }
  }

  function scaled(value, by) {
    if (by === 1) return value;
    if (typeof value === "number") return +(value * by).toFixed(4);
    if (value.includes(";")) return value.replace(/\breturn\s+([^;]+);/gi, `return ($1) * ${by};`);
    return `(${value}) * ${by}`;
  }
  const faster = (value, by) => (typeof value === "string" && by !== 1 ? value.replaceAll("variable.particle_age", `(variable.particle_age * ${by})`) : value);

  function tune(file, { size = 1, life = 1, speed = 1, amount = 1, spread = 1, lift = 0, tint = null }) {
    const copy = structuredClone(file), parts = copy.particle_effect.components, part = (name) => parts[`minecraft:${name}`];
    const billboard = part("particle_appearance_billboard"), lifetime = part("particle_lifetime_expression");
    billboard.size = billboard.size.map((axis) => scaled(axis, size));
    if (lifetime) lifetime.max_lifetime = scaled(lifetime.max_lifetime ?? 1, life);
    const pace = parts["minecraft:particle_initial_speed"];
    if (pace !== undefined) parts["minecraft:particle_initial_speed"] = Array.isArray(pace) ? pace.map((axis) => scaled(axis, speed)) : scaled(pace, speed);
    const spin = part("particle_initial_spin"), dynamic = part("particle_motion_dynamic"), path = part("particle_motion_parametric");
    if (spin?.rotation_rate) spin.rotation_rate = scaled(spin.rotation_rate, speed);
    if (dynamic) {
      if (dynamic.linear_acceleration) dynamic.linear_acceleration = dynamic.linear_acceleration.map((axis) => scaled(axis, +(speed * speed).toFixed(4)));
      if (dynamic.linear_drag_coefficient) dynamic.linear_drag_coefficient = scaled(dynamic.linear_drag_coefficient, speed);
    }
    if (path) {
      if (path.relative_position) path.relative_position = path.relative_position.map((axis, i) => (i === 1 ? faster(axis, speed) : scaled(faster(axis, speed), spread)));
      const direction = billboard.direction;
      if (direction?.mode === "custom" && direction.custom_direction) {
        direction.custom_direction = direction.custom_direction.map((axis) => faster(axis, speed));
      }
      if (path.rotation !== undefined) path.rotation = faster(path.rotation, speed);
    }
    if (lift && !path?.relative_position) {
      const motion = (parts["minecraft:particle_motion_dynamic"] ||= {}), push = (motion.linear_acceleration ||= [0, 0, 0]);
      push[1] = typeof push[1] === "number" ? +(push[1] + lift).toFixed(4) : `(${push[1]}) + ${lift}`;
    }
    for (const [key, shape] of Object.entries(parts)) {
      if (!key.startsWith("minecraft:emitter_shape_")) continue;
      if (shape.radius !== undefined) shape.radius = scaled(shape.radius, spread);
      if (shape.half_dimensions) shape.half_dimensions = shape.half_dimensions.map((axis, i) => (i === 1 ? axis : scaled(axis, spread)));
    }
    const steady = part("emitter_rate_steady"), instant = part("emitter_rate_instant");
    if (steady) {
      steady.spawn_rate = scaled(steady.spawn_rate ?? 1, amount);
      steady.max_particles = typeof steady.max_particles === "number" ? Math.ceil(steady.max_particles * Math.max(1, amount)) : scaled(steady.max_particles ?? 50, Math.max(1, amount));
    }
    if (instant && amount !== 1) {
      const count = instant.num_particles ?? 10;
      instant.num_particles = typeof count === "number" ? Math.max(1, Math.round(count * amount)) : `Math.max(1, Math.round((${count}) * ${amount}))`;
    }
    if (tint) parts["minecraft:particle_appearance_tinting"] = { color: tint };
    return copy;
  }

  return { TICK, Scene, evaluate, tune };
})();

if (typeof module !== "undefined") module.exports = Engine;
