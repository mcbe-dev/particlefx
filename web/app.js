{
  const TEXT = {
    all: "all", play: "play", pause: "pause", reset: "reset",
    motion: "motion", colors: "colors", view: "view", files: "files",
    size: "size", amount: "amount", life: "lifetime", speed: "speed", spread: "spread", lift: "lift", every: "repeat",
    hue: "hue", saturation: "saturation", light: "brightness", tint: "tint",
    pace: "speed", scenery: "backdrop", dusk: "dusk", day: "day", night: "night", cave: "cave", white: "white", info: "info", model: "model", span: "distance", script: "Script API", zoom: "zoom",
    path: "path", pointSpeed: "point speed", opacity: "point opacity",
    identifier: "name", json: "json", command: "command", texture: "texture", preview: "Preview", png: "PNG", gif: "GIF", failed: "failed", copy: "copy", save: "download", copied: "copied", blocked: "blocked",
  };
  const GROUPS = [...new Set(PARTICLES.flatMap(entry => entry.tags))].sort();
  const TABS = ["motion", "colors", "view", "info", "files"];
  const MOTION = [["size", 0.25, 3, 0.05, 1], ["amount", 0.25, 4, 0.25, 1], ["life", 0.25, 3, 0.05, 1], ["speed", 0.25, 3, 0.05, 1],
    ["spread", 0, 3, 0.05, 1], ["lift", -4, 4, 0.1, 0], ["every", 0.1, 10, 0.1, null]];
  const SHADES = [["hue", -180, 180, 5, 0], ["saturation", 0, 2, 0.05, 1], ["light", 0.4, 1.6, 0.05, 1]];
  const ZOOM = ["zoom", 0.5, 3, 0.1, 1];
  const VIEW_RANGES = [ZOOM, ["span", 0.5, 12, 0.25, 4], ["pointSpeed", 0.5, 3, 0.5, 1], ["opacity", 0, 100, 5, 100]];
  const RANGES = new Map([...MOTION, ...SHADES, ...VIEW_RANGES].map((range) => [range[0], range]));
  const UNITS = { every: "s", span: " blocks", opacity: "%", hue: "", lift: "" };
  const SCENES = { dusk: ["#3b3f52", "#2b2e3d"], day: ["#8fc0f2", "#6fa03c"], night: ["#141a33", "#22301f"], cave: ["#26262a", "#3a3a3e"], white: ["#ffffff", "#e4e4e4"] };
  const BODY = [[-0.225, 1.35, 0.45, 0.45, "#a9a3ad", 0.45], [-0.225, 0.675, 0.45, 0.675, "#8b8590", 0.225], [-0.45, 0.675, 0.225, 0.675, "#99939e", 0.225],
    [0.225, 0.675, 0.225, 0.675, "#7b7580", 0.225], [-0.225, 0, 0.225, 0.675, "#77717c", 0.225], [0, 0, 0.225, 0.675, "#68626d", 0.225]];
  const ANGLE = { yaw: 25, pitch: 12 };
  const GIF = { side: 480, shortest: 1.5 };
  const VALID = /^[a-z0-9_.-]+:[a-z0-9_.-]+$/;
  const $ = (id) => document.getElementById(id);
  const hex = (r, g, b) => `#${[r, g, b].map((c) => Math.round(c).toString(16).padStart(2, "0")).join("")}`;
  const numbers = (code) => [1, 3, 5].map((i) => parseInt(code.slice(i, i + 2), 16));
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let shelfSearch;
  const title = (item) => item.metadata?.name.en || item.name.replace(/^(effect|snowstorm)_/, "").replaceAll("_", " ").replace(/^./, (c) => c.toUpperCase());
  const slug = (name) => name.replaceAll("_", "-");
  const t = (key) => TEXT[key];

  const DEFAULT_VIEW = { layout: "row", pace: 1, scenery: "dusk", model: null, path: null,
    ...Object.fromEntries(VIEW_RANGES.map(([key, , , , value]) => [key, value])), mode: "free", phase: 0, ...ANGLE };
  const look = { ...DEFAULT_VIEW };
  const deep = Stage.create($("view"), true);
  let group = "all", tab = "motion", identifier, item, settings, usual, colors, tuned, texture, scene, playing = !calm, last = 0;

  function toHsl(r, g, b) {
    [r, g, b] = [r / 255, g / 255, b / 255];
    const top = Math.max(r, g, b), low = Math.min(r, g, b), l = (top + low) / 2, d = top - low;
    if (!d) return [0, 0, l];
    const h = top === r ? ((g - b) / d + 6) % 6 : top === g ? (b - r) / d + 2 : (r - g) / d + 4;
    return [h * 60, d / (1 - Math.abs(2 * l - 1)), l];
  }
  function fromHsl(h, s, l) {
    const a = s * Math.min(l, 1 - l);
    return [0, 8, 4].map((n) => {
      const k = (n + h / 30) % 12;
      return 255 * (l - a * Math.max(-1, Math.min(k - 3, 9 - k, 1)));
    });
  }
  function shade(code) {
    if (settings.hue === 0 && settings.saturation === 1 && settings.light === 1) return code;
    const [h, s, l] = toHsl(...numbers(code));
    return hex(...fromHsl((h + settings.hue + 360) % 360, Math.min(1, s * settings.saturation), Math.min(1, l * settings.light)));
  }

  function sheetOf(entry, recolor) {
    const canvas = document.createElement("canvas"), context = canvas.getContext("2d", { willReadFrequently: true });
    const layers = [entry, ...(entry.children || [])], effects = new Map();
    canvas.width = Math.max(...layers.map(({ image }) => image.width));
    canvas.height = layers.reduce((sum, { image }) => sum + image.height, 0);
    let offset = 0;
    for (const layer of layers) {
      context.drawImage(layer.image, 0, offset);
      if (layer !== entry) effects.set(layer.particle.particle_effect.description.identifier, { file: layer.particle, offset });
      offset += layer.image.height;
    }
    if (recolor) {
      const pixels = context.getImageData(0, 0, canvas.width, canvas.height), { data } = pixels;
      for (let i = 0; i < data.length; i += 4) {
        if (!data[i + 3]) continue;
        [data[i], data[i + 1], data[i + 2]] = numbers(recolor(hex(data[i], data[i + 1], data[i + 2])));
      }
      context.putImageData(pixels, 0, 0);
    }
    return { canvas, effects, tinted: new Map() };
  }
  function paletteOf(entry) {
    const { canvas } = sheetOf(entry), { data } = canvas.getContext("2d").getImageData(0, 0, canvas.width, canvas.height), found = new Map();
    for (let i = 0; i < data.length; i += 4) {
      if (data[i + 3]) {
        const code = hex(data[i], data[i + 1], data[i + 2]);
        found.set(code, (found.get(code) || 0) + 1);
      }
    }
    return [...found].sort((a, b) => b[1] - a[1]).slice(0, 12).map(([code]) => code);
  }

  function sprite(sheet, particle, file) {
    const effect = file.particle_effect, uv = effect.components["minecraft:particle_appearance_billboard"].uv;
    const material = effect.description.basic_render_parameters.material;
    const alpha = material === "particles_alpha" ? 1 : particle.color[3], tone = particle.color.slice(0, 3).map((c) => Math.round(c * 32) / 32);
    const [u, v, w, h] = particle.rect, sx = sheet.canvas.width / (uv.texture_width || 1), sy = sheet.canvas.height / (uv.texture_height || 1);
    const rect = [Math.round(u * sx), Math.round(v * sy), Math.max(1, Math.round(w * sx)), Math.max(1, Math.round(h * sy))];
    if (tone.every((c) => c === 1)) return [sheet.canvas, rect, alpha, material];
    const key = `${rect}|${tone}`;
    if (!sheet.tinted.has(key)) {
      const small = document.createElement("canvas"), context = small.getContext("2d");
      [small.width, small.height] = [rect[2], rect[3]];
      context.drawImage(sheet.canvas, ...rect, 0, 0, rect[2], rect[3]);
      const pixels = context.getImageData(0, 0, rect[2], rect[3]);
      for (let i = 0; i < pixels.data.length; i += 1) if (i % 4 < 3) pixels.data[i] *= tone[i % 4];
      context.putImageData(pixels, 0, 0);
      if (sheet.tinted.size > 600) sheet.tinted.clear();
      sheet.tinted.set(key, small);
    }
    return [sheet.tinted.get(key), [0, 0, rect[2], rect[3]], alpha, material];
  }

  function fit(canvas) {
    const ratio = Math.min(2, devicePixelRatio || 1), width = Math.round(canvas.clientWidth * ratio), height = Math.round(canvas.clientHeight * ratio);
    if (canvas.width !== width || canvas.height !== height) [canvas.width, canvas.height] = [width, height];
    return width > 0 && height > 0;
  }
  function film(paint, canvas, shown, sheet, file, options) {
    const target = options.body && shown.kind === "shackle"
      ? BODY.map(box => [...box.slice(0, 5), box[5], shown.span]) : [];
    shown = Rig.compose(shown, options.model, options);
    if (sheet.effects.size) file = sheet.displayFile;
    if (!paint) return draw(canvas, shown, sheet, file, options);
    paint(shown, sheet, file, { ...options, colors: SCENES[options.scenery], target, figure: options.body ? BODY : shown.markers });
  }
  function draw(canvas, shown, sheet, file, { scenery = "dusk", body = false, zoom = 1 } = {}) {
    const { width, height } = canvas;
    const context = canvas.getContext("2d"), { preview } = shown, [sky, floor] = SCENES[scenery];
    const scale = Math.min(width / preview.width, height / preview.height) * zoom, ground = Math.round(height * 0.86);
    context.fillStyle = sky;
    context.fillRect(0, 0, width, ground);
    context.fillStyle = floor;
    context.fillRect(0, ground, width, height - ground);
    context.imageSmoothingEnabled = false;
    const figure = () => {
      context.save();
      context.globalAlpha = body ? 1 : shown.markerAlpha;
      for (const [x, y, w, h, color] of body ? BODY : shown.markers) {
        context.fillStyle = color;
        context.fillRect(Math.round(width / 2 + x * scale), Math.round(ground - (y + h) * scale), Math.ceil(w * scale), Math.ceil(h * scale));
      }
      context.restore();
    };
    let standing = body || shown.markers.length > 0;
    for (const particle of [...shown.particles].sort((a, b) => a.position[2] - b.position[2])) {
      if (standing && particle.position[2] >= 0) {
        figure();
        standing = false;
      }
      if (!Stage.facesViewer(particle.normal)) continue;
      const [source, rect, alpha, material] = sprite(sheet, particle, file), w = 2 * particle.size[0] * scale, h = 2 * particle.size[1] * scale;
      if (w < 0.5 || h < 0.5) continue;
      context.save();
      context.translate(Math.round(width / 2 + particle.position[0] * scale), Math.round(ground - (preview.floor + particle.position[1]) * scale));
      if (particle.normal) {
        const { right, up } = Stage.axes(particle.normal, particle.rotation);
        context.transform(right[0], -right[1], -up[0], up[1], 0, 0);
      } else if (particle.rotation) context.rotate((-particle.rotation * Math.PI) / 180);
      context.globalAlpha = alpha;
      if (material === "particles_add") context.globalCompositeOperation = "lighter";
      context.drawImage(source, ...rect, Math.round(-w / 2), Math.round(-h / 2), Math.round(w), Math.round(h));
      context.restore();
    }
    if (standing) figure();
  }

  // Sample recent frame durations for warm-up and export. GIF encoding time
  // must not change which particles share a birth time.
  const cadence = [];
  function playback(shown, pace = 1) {
    const steps = !shown.previewStep && cadence.length
      ? cadence.map((dt) => dt * pace) : [shown.previewStep || Engine.TICK];
    let index = 0;
    return (until) => {
      while (shown.time + steps[index] <= until + 1e-9) {
        shown.step(steps[index]);
        index = (index + 1) % steps.length;
      }
      return shown;
    };
  }
  const parts = () => item.particle.particle_effect.components;
  const model = () => look.model ?? Rig.recommended(item);
  const path = () => look.path ?? (item.technique ? "wave" : "orbit");
  const optionsForView = () => ({ ...look, path: path(), model: model(), body: model() === "player" });

  function name() {
    const id = VALID.test(identifier) ? identifier : item.particle.particle_effect.description.identifier, [space, short] = id.split(":");
    tuned.particle_effect.description.identifier = id;
    tuned.particle_effect.description.basic_render_parameters.texture = `textures/particle/${space}/${short}`;
  }
  function simulation(file, preview, sheet, entry, options) {
    if (sheet.effects.size) {
      sheet.displayFile = structuredClone(file);
      const uv = sheet.displayFile.particle_effect.components["minecraft:particle_appearance_billboard"].uv;
      uv.texture_width = sheet.canvas.width;
      uv.texture_height = sheet.canvas.height;
    }
    if (Rig.active(entry.technique, options.model)) {
      return new Rig.Link(file, preview, entry.technique, options.model, options.span, { ...options, effects: sheet.effects });
    }
    return new Engine.Scene(file, preview, Math.random, sheet.effects);
  }
  function rebuild() {
    tuned = Engine.tune(item.particle, settings);
    // A link's width is the distance between anchors. Size controls its thickness.
    if (["grapple", "tether", "shackle"].includes(item.technique)) {
      const face = "minecraft:particle_appearance_billboard";
      tuned.particle_effect.components[face].size[0] = item.particle.particle_effect.components[face].size[0];
    }
    name();
    texture = sheetOf(item, (code) => colors.get(code) || shade(code));
    scene = playback(simulation(tuned, { ...item.preview, every: settings.every }, texture, item, { ...optionsForView(), customRepeat: settings.every !== usual.every }), look.pace)(item.technique === "shackle" ? 0 : 0.5);
  }
  function fresh() {
    usual = Object.fromEntries([...MOTION, ...SHADES].map(([key, , , , base]) => [key, base]));
    usual.every = Math.round((item.preview.every || item.seconds) * 10) / 10;
    settings = { ...usual, tint: null };
    colors = new Map();
  }

  const valueOf = (key) => (Object.hasOwn(DEFAULT_VIEW, key) ? look[key] : settings[key]);
  const baseOf = (key) => (Object.hasOwn(DEFAULT_VIEW, key) ? DEFAULT_VIEW[key] : usual[key]);
  const shownValue = (key) => `${valueOf(key)}${UNITS[key] ?? "x"}`;
  const filled = (key) => {
    const [, min, max] = RANGES.get(key);
    return `${((valueOf(key) - min) / (max - min)) * 100}%`;
  };
  const range = (key) => {
    const [, min, max, step] = RANGES.get(key);
    return `<input type="range" id="${key}" min="${min}" max="${max}" step="${step}" value="${valueOf(key)}" style="--at:${filled(key)}">`;
  };
  const slider = (key) => `<div class="slider${valueOf(key) === baseOf(key) ? "" : " changed"}"><label for="${key}">${t(key)}</label><button type="button" data-undo="${key}" aria-label="${t(key)} ${t("reset")}">${shownValue(key)}</button>${range(key)}</div>`;
  const choices = (key, options) => `<div class="field"><span>${t(key)}</span><div role="group" aria-label="${t(key)}">${options.map(([value, text, on]) => `<button type="button" data-look="${key}" data-value="${value}" aria-pressed="${on}">${text}</button>`).join("")}</div></div>`;
  const files = (key, actions) => `<div class="field"><span>${t(key)}</span><div role="group" aria-label="${t(key)}">${actions.map(([action, text]) => `<button type="button" data-action="${action}">${t(text)}</button>`).join("")}</div></div>`;
  const fileActions = () => files("preview", [["savepng", "png"], ["savegif", "gif"]])
    + files("json", [["copyjson", "copy"], ["savejson", "save"]])
    + (item?.technique ? files("script", [["script", "save"]]) : "")
    + (Rig.requiresScript(item?.technique) ? "" : files("command", [["copycommand", "copy"]]))
    + files("texture", [["savetexture", "save"]])
    + (item?.children ? '<div class="field"><span>All effects</span><button data-action="bundle">ZIP</button></div>' : "");
  function swatches() {
    return item.palette.map((code) => `<input type="color" data-color="${code}" value="${colors.get(code) || shade(code)}" aria-label="${code}">`).join("");
  }
  const PANELS = {
    motion() {
      const fixed = { amount: parts()["minecraft:emitter_rate_manual"], lift: parts()["minecraft:particle_motion_parametric"]?.relative_position };
      return `<div class="pair">${MOTION.filter(([key]) => !fixed[key]).map(([key]) => slider(key)).join("")}</div>`;
    },
    colors() {
      const tint = parts()["minecraft:particle_appearance_tinting"] ? `<div class="slider"><label for="tint">${t("tint")}</label><input type="color" id="tint" value="${settings.tint || "#ffffff"}"></div>` : "";
      return `<div class="pair">${SHADES.map(([key]) => slider(key)).join("")}${tint}</div><div class="swatches" id="swatches">${swatches()}</div>`;
    },
    view() {
      return choices("model", Rig.models.map((key, i) => [key, ["none", "player", "1 point", "2 points"][i], model() === key]))
        + (Rig.hasPoints(model()) ? choices("path", Rig.paths.map(key => [key, key, path() === key]))
          + '<div class="pair point-controls">' + (path() === "still" ? "" : slider("pointSpeed")) + slider("opacity") + "</div>" : "")
        + (Rig.active(item.technique, model()) ? slider("span") : "")
        + `<p class="tech">${Rig.hint(item, model(), path())}</p>`
        + choices("pace", [0.25, 0.5, 1, 2].map((pace) => [pace, `${pace}x`, pace === look.pace]))
        + choices("scenery", Object.keys(SCENES).map((key) => [key, t(key), key === look.scenery]))
        + `<div class="field"><label for="zoom">${t("zoom")}</label>${range("zoom")}</div>`;
    },
    info() {
      return '<div class="tech"><b id="about"></b>' + (item.technique ? '<br><button data-action="demo">Preview with 2 points</button>' : '') + '<dl>' + item.techniques.map(([name, detail]) =>
        `<dt>${name}</dt><dd>${detail}</dd>`).join("") + '</dl><button data-action="models">View models</button></div>';
    },
    files() {
      return `<div class="field"><label for="identifier">${t("identifier")}</label>
        <div><input type="text" id="identifier" spellcheck="false" autocapitalize="none" autocomplete="off" aria-invalid="${!VALID.test(identifier)}">
          <button type="button" data-action="copyname" title="Copy name" aria-label="Copy name">
            <svg viewBox="0 0 12 12" shape-rendering="crispEdges" aria-hidden="true"><path fill-rule="evenodd" d="M4 0h4v1h2v1h1v9h-1v1H2v-1H1V2h1V1h2zM5 1v1h2V1zM2 2v9h8V2H9v2H3V2zM4 6h4v1H4zM4 8h3v1H4z"/></svg>
          </button>
        </div></div>`
        + fileActions() + (TERMS ? '<p class="usage">Particles · <a href="https://creativecommons.org/publicdomain/zero/1.0/" target="_blank" rel="noopener">CC0 1.0</a> · Free for commercial use. No credit required. Site and renderer · MIT.</p>' : '');
    },
  };
  function panel() {
    $("panel").innerHTML = PANELS[tab]();
    if (tab === "info") {
      $("about").textContent = item.metadata?.description.en || item.about;
      shelfSearch?.detail(item, $("about"));
    }
    if (tab === "files") $("identifier").value = identifier;
  }
  function head() {
    const list = visible(), at = list.indexOf(item);
    $("name").textContent = title(item);
    $("place").textContent = at < 0 ? "" : `${at + 1}/${list.length}`;
    $("credit").hidden = !item.credit;
    if (item.credit) [$("credit").textContent, $("credit").href] = [item.credit.text, item.credit.url];
    $("tabs").innerHTML = TABS.map((key) => `<button type="button" role="tab" data-tab="${key}" aria-selected="${key === tab}" tabindex="${key === tab ? 0 : -1}">${t(key)}</button>`).join("");
    $("play").textContent = t(playing ? "pause" : "play");
  }

  const visible = () => PARTICLES.filter((entry) => !entry.card.hidden);
  let pending;
  function share() {
    clearTimeout(pending);
    const params = new URLSearchParams();
    for (const [key, value] of Object.entries(settings)) {
      if (value != null && value !== usual[key]) params.set(key, value);
    }
    for (const [key, code] of colors) params.set(key.slice(1), code.slice(1));
    for (const [key, value] of Object.entries(look)) {
      if (key === "phase" && look.mode !== "orbit") continue;
      if (value !== DEFAULT_VIEW[key]) params.set(key, typeof value === "number" ? +value.toFixed(5) : value);
    }
    const hash = "#" + slug(item.name) + (params.size ? "?" + params : "");
    if (location.hash !== hash) history.replaceState(history.state, "", hash);
  }
  // Coalesce continuous slider and wheel events to avoid browser history rate limits.
  function changed() {
    clearTimeout(pending);
    pending = setTimeout(share, 90);
  }
  function restore(params) {
    Object.assign(look, DEFAULT_VIEW);
    function number(key, low, high, target) {
      const raw = params.get(key);
      if (raw?.trim() && +raw >= low && +raw <= high) target[key] = +raw;
    }
    for (const [key, low, high] of RANGES.values()) number(key, low, high, Object.hasOwn(DEFAULT_VIEW, key) ? look : settings);
    number("yaw", -360, 360, look);
    number("pitch", 0, 85, look);
    number("phase", 0, 2 * Math.PI, look);
    if (!Number.isInteger(look.pointSpeed * 2)) look.pointSpeed = DEFAULT_VIEW.pointSpeed;
    if ([0.25, 0.5, 1, 2].includes(+params.get("pace"))) look.pace = +params.get("pace");
    if (Object.hasOwn(SCENES, params.get("scenery"))) look.scenery = params.get("scenery");
    if (["true", "false"].includes(params.get("body"))) look.model = params.get("body") === "true" ? "player" : "none";
    if (Rig.models.includes(params.get("model"))) look.model = params.get("model");
    if (Rig.paths.includes(params.get("path"))) look.path = params.get("path");
    if (params.get("layout") === "split") look.layout = "split";
    if (["orbit", "three", "four"].includes(params.get("mode"))) look.mode = params.get("mode");
    if (parts()["minecraft:particle_appearance_tinting"] && /^#[a-f0-9]{6}$/i.test(params.get("tint"))) settings.tint = params.get("tint");
    for (const code of item.palette) {
      const value = params.get(code.slice(1));
      if (/^[a-f0-9]{6}$/i.test(value)) colors.set(code, "#" + value);
    }
  }
  function loadImages(entry) {
    return entry.loading ??= Promise.all([entry, ...(entry.children || [])].map(layer => {
      layer.image = new Image();
      layer.image.src = layer.texture;
      return layer.image.decode();
    })).then(() => { entry.ready = true; });
  }

  let requested;
  async function select(entry, params) {
    clearTimeout(pending);
    requested = entry;
    if (!entry.ready) {
      await loadImages(entry);
      if (requested !== entry) return;
    }
    hideFiles();
    item = entry;
    item.palette ??= paletteOf(item);
    RANGES.get("span")[2] = Rig.maxSpan(item.technique);
    look.span = Math.min(look.span, Rig.maxSpan(item.technique));
    identifier = item.particle.particle_effect.description.identifier;
    fresh();
    if (params) restore(params);
    $("stage").style.backgroundColor = SCENES[look.scenery][0];
    rebuild();
    cameraMode(look.mode);
    head();
    panel();
    if (!$("sheet").open) $("sheet").showModal();
  }
  function open(entry) {
    history.pushState({ opened: true }, "", `#${slug(entry.name)}`);
    select(entry);
  }
  function step(by) {
    const current = requested || item;
    const list = visible().includes(current) ? visible() : PARTICLES, entry = list[(list.indexOf(current) + by + list.length) % list.length];
    select(entry);
  }
  function close() {
    if (history.state?.opened) return history.back();
    history.replaceState(null, "", location.pathname + location.search);
    follow();
  }
  function follow() {
    clearTimeout(pending);
    requested = null;
    const [id, query] = location.hash.slice(1).split("?");
    const wanted = PARTICLES.find((entry) => slug(entry.name) === id);
    if (wanted) return select(wanted, new URLSearchParams(query));
    if (!$("sheet").open) return;
    hideFiles();
    $("sheet").close();
    item.card.scrollIntoView({ block: "nearest" });
    item.card.focus({ preventScroll: true });
  }

  function filter() {
    const query = $("search").value.trim().toLowerCase();
    for (const entry of PARTICLES) {
      const names = `${entry.name.replaceAll("_", " ")} ${entry.name} ${entry.about} ${entry.tags.join(" ")} ${entry.features} ${entry.technique ? "script api" : ""}`.toLowerCase();
      entry.card.hidden = (group !== "all" && !entry.tags.includes(group)) || !names.includes(query);
    }
    for (const section of $("shelf").children) {
      section.hidden = !section.querySelector(".tile:not([hidden])");
    }
    $("none").hidden = visible().length > 0;
  }
  function label() {
    for (const key of ["all", ...GROUPS]) {
      const chip = document.createElement("button"), count = document.createElement("span");
      chip.type = "button";
      chip.dataset.group = key;
      chip.setAttribute("aria-pressed", key === group);
      count.textContent = PARTICLES.filter(entry => key === "all" || entry.tags.includes(key)).length;
      chip.append(key, count);
      $("groups").append(chip);
    }
  }

  let noticeTimer;
  function notify(text) {
    clearTimeout(noticeTimer);
    $("notice").textContent = text;
    noticeTimer = setTimeout(() => { $("notice").textContent = ""; }, 1500);
  }
  function say(button, key) {
    if (button.closest("#canvas-files") || button.dataset.action === "copyname") return notify(t(key));
    const text = button.textContent;
    if (button.dataset.busy) return;
    button.dataset.busy = "1";
    button.textContent = t(key);
    setTimeout(() => {
      button.textContent = text;
      delete button.dataset.busy;
    }, 1200);
  }
  async function copy(text, button) {
    try {
      await navigator.clipboard.writeText(text);
      say(button, "copied");
      return true;
    } catch {
      say(button, "blocked");
      return false;
    }
  }
  function save(url, extension, stem = tuned.particle_effect.description.identifier.split(":")[1]) {
    const link = document.createElement("a");
    link.href = url;
    link.download = `${stem}.${extension}`;
    link.click();
  }
  function keep(blob, extension, stem) {
    const url = URL.createObjectURL(blob);
    save(url, extension, stem);
    setTimeout(() => URL.revokeObjectURL(url), 10000);
  }
  const json = () => `${JSON.stringify(tuned, null, 2)}\n`;

  // Keep a whole number of bursts in a turn, even for fast emitters.
  const orbitSeconds = (every) => every * Math.ceil(4 / every - 1e-9);
  const multiView = mode => mode === "three" || mode === "four";

  function cameraMode(mode) {
    if (mode === "orbit" && look.mode !== mode) {
      look.phase = Math.acos(Math.max(-1, Math.min(1, (36 - look.pitch) / 26)));
    }
    look.mode = mode;
    $("cameras").querySelector('[data-mode="three"]').title = look.layout === "row" ? "Switch to 1 + 2" : "Switch to 1 + 1 + 1";
    share();
    $("stage").classList.toggle("multi", multiView(mode));
    for (const button of $("cameras").children) button.setAttribute("aria-pressed", button.dataset.mode === mode);
  }
  function advanceCamera(view, turns) {
    view.yaw = (view.yaw + 360 * turns) % 360;
    view.phase = (view.phase + 2 * Math.PI * turns) % (2 * Math.PI);
    view.pitch = 36 - 26 * Math.cos(view.phase);
  }

  function capture(format) {
    const view = $("view"), options = optionsForView();
    fit(view);
    const file = tuned, sheet = texture, shown = scene.fork();
    const stem = file.particle_effect.description.identifier.split(":")[1];
    const name = stem + "-" + (({ three: "3-view", four: "4-view" })[options.mode] || options.mode);
    const canvas = document.createElement("canvas");
    if (multiView(options.mode)) {
      const grid = options.mode === "four" || options.layout === "split";
      const side = format === "gif" ? 360 : 720;
      canvas.height = side * (grid ? 2 : 1);
      canvas.width = side * (grid ? 2 : 3);
    } else {
      const scale = format === "gif" ? Math.min(1, GIF.side / Math.max(view.width, view.height)) : 1;
      canvas.width = Math.max(1, Math.round(view.width * scale));
      canvas.height = Math.max(1, Math.round(view.height * scale));
    }
    const paint = deep && Stage.create(canvas, format === "png");
    if (deep && !paint) throw new Error("Could not create a WebGL export context");
    return {
      canvas, name, options, shown,
      render: () => film(paint, canvas, shown, sheet, file, options),
      release: () => { if (paint) canvas.getContext("webgl").getExtension("WEBGL_lose_context")?.loseContext(); },
    };
  }

  async function record({ options, shown, canvas, render }, progress) {
    const every = Rig.cycle(shown, options), orbiting = options.mode === "orbit";
    const seconds = orbiting ? orbitSeconds(every) : Math.ceil(GIF.shortest / every - 1e-9) * every;
    const seek = playback(shown, options.pace), start = shown.time;
    const fps = multiView(options.mode) && seconds <= 4 && options.pace <= 1 ? 30 : 15;
    const count = Math.round(seconds * fps);
    const { width, height } = canvas, copied = document.createElement("canvas");
    copied.width = width;
    copied.height = height;
    const context = copied.getContext("2d", { willReadFrequently: true });
    const reel = new Gif.Film(width, height);
    let rested = performance.now();
    const rest = async (done) => {
      if (performance.now() - rested < 30) return;
      progress(done);
      await new Promise((go) => setTimeout(go));
      rested = performance.now();
    };
    for (let i = 0; i < count; i++) {
      seek(start + i * seconds / count);
      render();
      context.drawImage(canvas, 0, 0);
      reel.add(context.getImageData(0, 0, width, height).data);
      if (orbiting) advanceCamera(options, 1 / count);
      await rest((i + 1) / count / 2);
    }
    return reel.finish(100 * seconds / count / options.pace, (done) => rest(0.5 + done / 2));
  }

  function hideFiles() {
    $("canvas-files").hidden = true;
  }

  function openFiles(x, y) {
    const menu = $("canvas-files");
    menu.innerHTML = '<button class="edit" type="button" data-action="edit"><span></span>edit</button>' + fileActions();
    menu.querySelector(".edit span").textContent = identifier;
    menu.hidden = false;
    menu.style.left = Math.max(8, Math.min(x, $("sheet").clientWidth - menu.offsetWidth - 8)) + "px";
    menu.style.top = Math.max(8, Math.min(y, $("sheet").clientHeight - menu.offsetHeight - 8)) + "px";
    menu.scrollTop = 0;
    menu.querySelector("button").focus({ preventScroll: true });
  }

  function bindFiles() {
    const menu = $("canvas-files"), canvas = $("view");
    menu.onclick = ({ target }) => {
      const button = target.closest("button");
      if (!button) return;
      hideFiles();
      if (button.dataset.action === "edit") {
        turn("files");
        $("identifier").focus();
        $("identifier").select();
      } else {
        canvas.focus({ preventScroll: true });
        ACTIONS[button.dataset.action](button);
      }
    };
    menu.onkeydown = (event) => {
      const buttons = [...menu.querySelectorAll("button:enabled")];
      const by = { ArrowDown: 1, ArrowUp: -1, ArrowLeft: -1, ArrowRight: 1 }[event.key];
      if (event.key === "Escape") {
        event.preventDefault();
        hideFiles();
        canvas.focus({ preventScroll: true });
      } else if (by) {
        event.preventDefault();
        buttons[(buttons.indexOf(event.target) + by + buttons.length) % buttons.length].focus();
      }
      event.stopPropagation();
    };
    $("sheet").addEventListener("focusin", ({ target }) => {
      if (!menu.contains(target)) hideFiles();
    });
    $("sheet").addEventListener("pointerdown", ({ target }) => {
      if (!menu.contains(target)) hideFiles();
    });
    addEventListener("resize", hideFiles);
  }

  const codecs = /*CODECS*/false;
  let optimizing = false;
  async function smaller(original, label) {
    if (!codecs || optimizing || location.protocol === "file:" || !window.Worker || !window.WebAssembly) return original;
    let worker, timer;
    optimizing = true;
    label.textContent = "Optimizing…";
    try {
      worker = new Worker("./codecs/optimizer.js");
      const result = await new Promise((resolve) => {
        timer = setTimeout(() => resolve(null), 30000);
        worker.onmessage = ({ data }) => resolve(data);
        worker.onerror = worker.onmessageerror = (event) => {
          event.preventDefault();
          resolve(null);
        };
        worker.postMessage(original);
      });
      if (result instanceof Blob && result.type === original.type && result.size && result.size < original.size) return result;
    } catch {
      // Workers or WebAssembly may be unavailable under a restrictive browser policy.
    } finally {
      clearTimeout(timer);
      worker?.terminate();
      optimizing = false;
      if (label === $("notice") && label.textContent === "Optimizing…") label.textContent = "";
    }
    return original;
  }

  async function downloadView(button, format, textureOnly = false) {
    if (button.disabled) return;
    button.disabled = true;
    const quick = button.closest("#canvas-files");
    const label = quick ? $("notice") : button, title = button.textContent;
    let shot;
    try {
      if (!textureOnly) shot = capture(format);
      const stem = shot?.name ?? tuned.particle_effect.description.identifier.split(":")[1];
      let blob;
      if (format === "png") {
        shot?.render();
        const canvas = textureOnly ? layerImage(item, 0) : shot.canvas;
        blob = await new Promise(resolve => canvas.toBlob(resolve, "image/png"));
        if (!blob) return save(canvas.toDataURL(), format, stem);
      } else {
        blob = await record(shot, (done) => { label.textContent = `${Math.round(100 * done)}%`; });
      }
      shot?.release();
      shot = null;
      keep(await smaller(blob, label), format, stem);
    } catch (error) {
      console.error(error);
      button.textContent = title;
      say(button, "failed");
    } finally {
      shot?.release();
      if (quick && format === "gif" && $("notice").textContent.endsWith("%")) $("notice").textContent = "";
      button.disabled = false;
      if (!button.dataset.busy) button.textContent = title;
    }
  }
  function layerImage(entry, offset) {
    if (!item.children) return texture.canvas;
    const canvas = document.createElement("canvas");
    canvas.width = entry.image.width;
    canvas.height = entry.image.height;
    canvas.getContext("2d").drawImage(texture.canvas, 0, -offset);
    return canvas;
  }

  // Store PNGs and JSON directly in a ZIP so local/offline viewers need no CDN.
  function saveBundle() {
    const encoder = new TextEncoder(), records = [], directory = [];
    let cursor = 0;
    const u16 = n => [n & 255, n >>> 8 & 255];
    const u32 = n => [...u16(n), ...u16(n >>> 16)];
    function add(path, bytes) {
      const filename = encoder.encode(path);
      let crc = -1;
      for (const byte of bytes) {
        crc ^= byte;
        for (let i = 0; i < 8; i++) crc = (crc >>> 1) ^ (crc & 1 ? 0xedb88320 : 0);
      }
      const fields = [20, 0, 0, 8, 0, 0, 0, 0, 33, 0, ...u32(~crc),
        ...u32(bytes.length), ...u32(bytes.length), ...u16(filename.length), 0, 0];
      const header = new Uint8Array([80, 75, 3, 4, ...fields, ...filename]);
      records.push(header, bytes);
      directory.push(new Uint8Array([80, 75, 1, 2, 20, 0, ...fields,
        ...Array(10).fill(0), ...u32(cursor), ...filename]));
      cursor += header.length + bytes.length;
    }
    if (TERMS) add("ParticleFX-CC0.txt", encoder.encode(TERMS.particleNotice));
    for (const layer of [item, ...item.children]) {
      const file = layer === item ? tuned : layer.particle;
      const { identifier, basic_render_parameters } = file.particle_effect.description;
      const offset = texture.effects.get(identifier)?.offset || 0;
      add("particles/" + identifier.replace(":", "/") + ".json", encoder.encode(JSON.stringify(file, null, 2)));
      const png = layerImage(layer, offset).toDataURL().split(",")[1];
      add(basic_render_parameters.texture + ".png", Uint8Array.from(atob(png), c => c.charCodeAt(0)));
    }
    const count = u16(directory.length), length = directory.reduce((size, block) => size + block.length, 0);
    const end = new Uint8Array([80, 75, 5, 6, 0, 0, 0, 0, ...count, ...count, ...u32(length), ...u32(cursor), 0, 0]);
    keep(new Blob([...records, ...directory, end], { type: "application/zip" }), "zip");
  }

  const ACTIONS = {
    demo: () => {
      look.model = "two";
      rebuild();
      share();
      turn("view");
    },
    models: () => turn("view"),
    script: () => keep(new Blob([TERMS ? "// SPDX-License-Identifier: CC0-1.0\n// https://creativecommons.org/publicdomain/zero/1.0/\n" : "", Rig.script(item.technique, tuned.particle_effect.description.identifier)], { type: "text/javascript" }), "js"),
    copyname: (button) => copy($("identifier").value, button),
    copyjson: (button) => copy(json(), button),
    copycommand: (button) => copy(`/particle ${tuned.particle_effect.description.identifier} ~ ~${item.preview.floor < 0.5 ? "" : 1} ~`, button),
    savejson: () => keep(new Blob([json()], { type: "application/json" }), "json"),
    savetexture: (button) => downloadView(button, "png", true),
    bundle: () => saveBundle(),
    savepng: (button) => downloadView(button, "png"),
    savegif: (button) => downloadView(button, "gif"),
  };

  function slide(input) {
    const key = input.id;
    if (Object.hasOwn(DEFAULT_VIEW, key)) look[key] = +input.value;
    else settings[key] = +input.value;
    if (!Object.hasOwn(DEFAULT_VIEW, key) || key === "span") rebuild();
    if (key === "pointSpeed" && scene instanceof Rig.Link) scene.setPointSpeed(look.pointSpeed);
    input.style.setProperty("--at", filled(key));
    const row = input.closest(".slider");
    if (row) {
      row.classList.toggle("changed", valueOf(key) !== baseOf(key));
      row.querySelector("button").textContent = shownValue(key);
    }
    changed();
    if (Object.hasOwn(DEFAULT_VIEW, key)) return;
    if ($("swatches")) $("swatches").innerHTML = swatches();
  }
  function toggle() {
    playing = !playing;
    head();
  }
  function shuffle() {
    const between = (low, high) => low + (high - low) * Math.random();
    fresh();
    for (const [key, low, high] of [["size", 0.7, 1.6], ["amount", 0.5, 2.5], ["life", 0.7, 1.6], ["speed", 0.6, 1.8], ["spread", 0.6, 1.6]]) {
      settings[key] = Math.round(between(low, high) * 20) / 20;
    }
    if (parts()["minecraft:emitter_rate_manual"]) settings.amount = 1;
    settings.hue = Math.round(between(-180, 180) / 5) * 5;
    if (parts()["minecraft:particle_appearance_tinting"]) settings.tint = hex(...fromHsl(between(0, 360), 0.8, 0.65));
    rebuild();
    panel();
    share();
  }
  function magnify(by) {
    const [, low, high] = ZOOM;
    look.zoom = Math.round(100 * Math.max(low, Math.min(high, look.zoom * by))) / 100;
    changed();
    if (!$("zoom")) return;
    $("zoom").value = look.zoom;
    $("zoom").style.setProperty("--at", filled("zoom"));
  }
  function handle() {
    const stage = $("stage"), held = new Map();
    let moved = 0, start, hold;
    const spread = () => { const [a, b] = [...held.values()]; return Math.hypot(a[0] - b[0], a[1] - b[1]); };
    stage.classList.toggle("deep", !!deep);
    $("cameras").hidden = !deep;
    $("cameras").onclick = ({ target }) => {
      const mode = target.dataset.mode;
      if (!mode) return;
      if (mode === "three" && look.mode === mode) look.layout = look.layout === "row" ? "split" : "row";
      cameraMode(mode);
    };
    const canvas = $("view");
    function context(x, y) {
      clearTimeout(hold);
      held.clear();
      openFiles(x, y);
    }
    // A long press may synthesize a mouse click on the menu just opened under the finger.
    canvas.addEventListener("touchend", (event) => {
      if (!$("canvas-files").hidden && event.cancelable) event.preventDefault();
    }, { passive: false });
    canvas.oncontextmenu = (event) => {
      event.preventDefault();
      context(event.clientX, event.clientY);
    };
    canvas.onkeydown = (event) => {
      if (event.key !== "ContextMenu" && !(event.shiftKey && event.key === "F10")) return;
      event.preventDefault();
      const rect = canvas.getBoundingClientRect();
      context(rect.left + rect.width / 2, rect.top + rect.height / 2);
    };
    stage.addEventListener("pointerdown", (event) => {
      if (event.target.closest("button") || event.button !== 0) return;
      if (!$("canvas-files").hidden) {
        hideFiles();
        return;
      }
      clearTimeout(hold);
      if (event.target === canvas && event.pointerType === "touch" && !held.size) {
        hold = setTimeout(() => context(event.clientX, event.clientY), 550);
      }
      if (!held.size) [moved, start] = [0, [event.clientX, event.clientY]];
      held.set(event.pointerId, [event.clientX, event.clientY]);
      if (deep) stage.setPointerCapture(event.pointerId);
    });
    stage.addEventListener("pointermove", (event) => {
      const from = held.get(event.pointerId);
      if (!from) return;
      const x = event.clientX - from[0], y = event.clientY - from[1], before = held.size === 2 ? spread() : 0;
      held.set(event.pointerId, [event.clientX, event.clientY]);
      moved = Math.max(moved, held.size > 1 ? Infinity : Math.hypot(event.clientX - start[0], event.clientY - start[1]));
      if (moved >= 8) clearTimeout(hold);
      if (!deep) return;
      if (before) magnify(spread() / before);
      else if (held.size === 1 && moved >= 8 && !multiView(look.mode)) {
        if (look.mode === "orbit") cameraMode("free");
        look.yaw = (look.yaw - x * 0.5) % 360;
        look.pitch = Math.max(0, Math.min(85, look.pitch + y * 0.4));
      }
    });
    stage.addEventListener("pointercancel", (event) => { clearTimeout(hold); held.delete(event.pointerId); });
    stage.addEventListener("pointerup", (event) => {
      clearTimeout(hold);
      if (!held.delete(event.pointerId) || held.size) return;
      const x = event.clientX - start[0], y = event.clientY - start[1];
      if (moved >= 8) share();
      if (moved < 8) toggle();
      else if (!deep && Math.abs(x) > 40 && Math.abs(x) > 1.5 * Math.abs(y)) step(x < 0 ? 1 : -1);
    });
    stage.addEventListener("wheel", (event) => {
      event.preventDefault();
      magnify(Math.exp(-event.deltaY * 0.0015));
    }, { passive: false });
  }
  function turn(to) {
    tab = to;
    head();
    panel();
    $("panel").scrollTop = 0;
  }

  function arrange(newest) {
    const sectionName = group === "all" && newest ? "newest" : group;
    for (const section of $("shelf").children) {
      const key = section.dataset.group;
      const cards = sectionName === "all" ? PARTICLES.filter(entry => entry.tags[0] === key)
        : key === sectionName ? PARTICLES : [];
      section.lastChild.replaceChildren(...cards.map(entry => entry.card));
    }
    filter();
  }

  function bind() {
    $("panel").addEventListener("input", ({ target }) => {
      if (target.type === "range") return slide(target);
      if (target.id === "identifier") {
        identifier = target.value.trim().toLowerCase();
        target.setAttribute("aria-invalid", !VALID.test(identifier));
        return name();
      }
      if (target.id === "tint") settings.tint = target.value;
      else colors.set(target.dataset.color, target.value);
      changed();
      rebuild();
    });
    $("panel").addEventListener("click", (event) => {
      const target = event.target.closest("button");
      if (!target) return;
      const { undo, look: key, value, action } = target.dataset;
      if (undo) {
        $(undo).value = baseOf(undo);
        slide($(undo));
      } else if (key) {
        if (key === "scenery") $("stage").style.backgroundColor = SCENES[value][0];
        look[key] = key === "pace" ? +value : value;
        if ((key === "model" || key === "path") && item.technique) rebuild();
        share();
        panel();
        $("panel").querySelector(`[data-look="${key}"][data-value="${value}"]`).focus({ preventScroll: true });
      } else if (action) ACTIONS[action](target);
    });
    $("tabs").addEventListener("click", ({ target }) => { if (target.dataset.tab) turn(target.dataset.tab); });
    $("tabs").addEventListener("keydown", (event) => {
      const by = { ArrowLeft: -1, ArrowRight: 1 }[event.key];
      if (!by) return;
      event.stopPropagation();
      turn(TABS[(TABS.indexOf(tab) + by + TABS.length) % TABS.length]);
      $("tabs").querySelector("[aria-selected=true]").focus();
    });
    bindFiles();
    $("sheet").addEventListener("keydown", (event) => {
      if (event.target.tagName === "INPUT") return;
      if (event.key === "ArrowLeft") step(-1);
      if (event.key === "ArrowRight") step(1);
    });
    $("sheet").addEventListener("cancel", (event) => {
      event.preventDefault();
      close();
    });
    $("close").onclick = close;
    $("previous").onclick = () => step(-1);
    $("next").onclick = () => step(1);
    $("play").onclick = toggle;
    $("shuffle").onclick = shuffle;
    $("reset").onclick = () => { Object.assign(look, DEFAULT_VIEW); fresh(); cameraMode("free"); rebuild(); panel(); };
    if (TERMS) {
      shelfSearch = browseReferences(PARTICLES, TERMS, { copy, follow, open, title });
      shelfSearch.start();
      handle();
      return;
    }
    $("search").addEventListener("input", filter);
    $("search").addEventListener("keydown", (event) => { if (event.key === "Enter") event.target.blur(); });
    const grouped = PARTICLES.slice();
    $("newest").hidden = !grouped.some(entry => entry.added != null);
    let newest = false;
    function restoreList() {
      const params = new URLSearchParams(location.search);
      const category = params.get("category");
      const next = GROUPS.includes(category) ? category : "all";
      const sorted = !$("newest").hidden && params.get("sort") === "newest";
      if (group === next && newest === sorted) return;
      if (newest !== sorted) {
        newest = sorted;
        $("newest").setAttribute("aria-pressed", newest);
        if (newest) PARTICLES.sort((a, b) => (a.added ?? Infinity) - (b.added ?? Infinity));
        else PARTICLES.splice(0, PARTICLES.length, ...grouped);
      }
      group = next;
      for (const chip of $("groups").children) chip.setAttribute("aria-pressed", chip.dataset.group === group);
      arrange(newest);
      $("groups").querySelector('[aria-pressed="true"]').scrollIntoView({ block: "nearest", inline: "center" });
    }
    function navigateList(category, sorted) {
      if (category === group && sorted === newest) return;
      const url = new URL(location.href);
      url.hash = "";
      if (category === "all") url.searchParams.delete("category");
      else url.searchParams.set("category", category);
      if (sorted) url.searchParams.set("sort", "newest");
      else url.searchParams.delete("sort");
      history.pushState(null, "", url);
      restoreList();
      const bar = document.querySelector(".bar");
      if (bar.getBoundingClientRect().top <= 0) scrollTo(0, $("shelf").offsetTop - bar.offsetHeight);
    }
    $("newest").onclick = () => navigateList(group, !newest);
    $("groups").onclick = ({ target }) => {
      const button = target.closest("button");
      if (button) navigateList(button.dataset.group, newest);
    };
    restoreList();
    addEventListener("popstate", () => {
      restoreList();
      follow();
    });
    handle();
  }

  // One WebGL canvas for the entire shelf. Copy each frame before repainting
  // it so the number of active WebGL contexts stays independent of list size.
  const tileStage = document.createElement("canvas");
  const paintTile = Stage.create(tileStage, false);
  function drawTile(entry) {
    const canvas = entry.card.firstChild;
    if (!fit(canvas)) return false;
    if (!paintTile) {
      film(null, canvas, entry.scene, entry.sheet, entry.particle, entry.thumbnail);
      return true;
    }
    // Grid columns can differ by a pixel. Avoid reallocating the drawing
    // buffer for each neighbour.
    if (Math.abs(tileStage.width - canvas.width) > 1 || tileStage.height !== tileStage.width) {
      tileStage.width = tileStage.height = canvas.width;
    }
    film(paintTile, tileStage, entry.scene, entry.sheet, entry.particle, entry.thumbnail);
    const context = canvas.getContext("2d");
    context.imageSmoothingEnabled = false;
    context.drawImage(tileStage, 0, 0, canvas.width, canvas.height);
    return true;
  }

  const nearby = new Set();
  function frame(now) {
    const passed = last ? Math.min(0.1, (now - last) / 1000) : 0;
    if (last && passed > 0 && passed < 0.1) {
      cadence.push(passed);
      if (cadence.length > 120) cadence.shift();
    }
    last = now;
    requestAnimationFrame(frame);
    if ($("sheet").open) {
      const elapsed = playing ? passed * look.pace : 0;
      if (look.mode === "orbit") advanceCamera(look, elapsed / orbitSeconds(settings.every));
      scene.advance(elapsed);
      if (fit($("view"))) film(deep, $("view"), scene, texture, tuned, optionsForView());
      return;
    }
    // Always start at least one tile, even if drawing prior tiles took a full frame.
    let deadline;
    for (const entry of nearby) {
      if (!entry.ready) continue;
      if (!entry.scene) {
        if (deadline && performance.now() >= deadline) continue;
        deadline ??= performance.now() + 8;
        entry.sheet = sheetOf(entry);
        entry.scene = playback(simulation(entry.particle, entry.preview, entry.sheet, entry, entry.thumbnail))(0.7);
      }
      if (!entry.scene.advance(calm ? 0 : passed) && entry.drawn) continue;
      entry.drawn = drawTile(entry);
    }
  }

  function shelve(entry, watcher) {
    entry.thumbnail = { ...Stage.thumbnail(entry), scenery: "dusk", mode: "free" };
    if (Rig.requiresScript(entry.technique)) Object.assign(entry.thumbnail, { model: Rig.recommended(entry), span: 4, body: false });
    entry.card = document.createElement("button");
    entry.techniques = Rig.features(entry);
    entry.features = entry.techniques.map(([name]) => name).join(" · ");
    entry.card.title = entry.features;
    entry.card.type = "button";
    entry.card.className = "tile";
    const name = document.createElement("span"), tags = document.createElement("small");
    name.textContent = title(entry);
    tags.textContent = [Rig.labels[entry.technique], ...entry.tags].filter(Boolean).join(" · ");
    entry.card.append(document.createElement("canvas"), name, tags);
    entry.card.onclick = () => open(entry);
    watcher.observe(entry.card);
    return entry.card;
  }
  async function start() {
    const byCard = new Map();
    const watcher = new IntersectionObserver((seen) => {
      for (const { target, isIntersecting } of seen) {
        const entry = byCard.get(target);
        if (!isIntersecting) {
          nearby.delete(entry);
          continue;
        }
        entry.drawn = false;
        nearby.add(entry);
        loadImages(entry);
      }
    }, { rootMargin: "100px" });
    PARTICLES.sort((a, b) => a.tags[0].localeCompare(b.tags[0]));
    for (const entry of PARTICLES) byCard.set(shelve(entry, watcher), entry);
    for (const key of ["newest", ...GROUPS]) {
      const section = document.createElement("section"), grid = document.createElement("div");
      section.dataset.group = key;
      grid.className = "grid";
      grid.append(...PARTICLES.filter(entry => entry.tags[0] === key).map(entry => entry.card));
      const heading = document.createElement("h2");
      heading.textContent = key;
      section.append(heading, grid);
      $("shelf").append(section);
    }
    label();
    if (!TERMS) filter();
    bind();
    follow();
    requestAnimationFrame(frame);
  }
  start();
}
