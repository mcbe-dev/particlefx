// Shared by the interactive player and the offline Chromium capture tool.
const Preview = (() => {
  const SCENES = { dusk: ["#3b3f52", "#2b2e3d"], day: ["#8fc0f2", "#6fa03c"], night: ["#141a33", "#22301f"], cave: ["#26262a", "#3a3a3e"], white: ["#ffffff", "#e4e4e4"] };
  const BODY = [[-0.225, 1.35, 0.45, 0.45, "#a9a3ad", 0.45], [-0.225, 0.675, 0.45, 0.675, "#8b8590", 0.225], [-0.45, 0.675, 0.225, 0.675, "#99939e", 0.225],
    [0.225, 0.675, 0.225, 0.675, "#7b7580", 0.225], [-0.225, 0, 0.225, 0.675, "#77717c", 0.225], [0, 0, 0.225, 0.675, "#68626d", 0.225]];
  const hex = (r, g, b) => `#${[r, g, b].map((c) => Math.round(c).toString(16).padStart(2, "0")).join("")}`;
  const numbers = (code) => [1, 3, 5].map((i) => parseInt(code.slice(i, i + 2), 16));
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
  function loadImages(entry) {
    return entry.loading ??= Promise.all([entry, ...(entry.children || [])].map(layer => {
      layer.image = new Image();
      layer.image.src = layer.texture;
      return layer.image.decode();
    })).then(() => { entry.ready = true; });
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

  function paint(render, scene, shown, sheet, file, options) {
    const target = options.body && scene.kind === "shackle"
      ? BODY.map(box => [...box, scene.span]) : [];
    render(shown, sheet, file, { ...options, colors: SCENES[options.scenery], target,
      figure: options.body ? BODY : shown.markers });
  }

  // Create a separate random stream per cast. Rewinding replays the same inputs.
  function randomStream(seed) {
    let value = seed >>> 0;
    return () => {
      value = (Math.imul(1664525, value) + 1013904223) >>> 0;
      return value / 4294967296;
    };
  }

  async function timeline(entry, settings = {}) {
    await loadImages(entry);
    const sheet = sheetOf(entry, settings.recolor);
    const model = settings.model === "auto" || !settings.model ? Rig.recommended(entry) : settings.model;
    const options = { model, body: model === "player", span: settings.span ?? 4,
      path: settings.path || (entry.technique ? "wave" : "orbit"), pointSpeed: settings.pointSpeed ?? 1, customRepeat:!!settings.every,
      scenery: settings.scenery || "dusk", zoom: settings.zoom ?? 1 };
    const seed = settings.seed ?? 42, fps = settings.fps || 60;
    const preview = settings.yaw == null ? entry.preview :
      { ...entry.preview, variables: { ...entry.preview.variables, yaw:settings.yaw } };
    const create = () => {
      const scene = simulation(entry.particle, preview, sheet, entry, options);
      scene.random = randomStream(seed);
      if (entry.external) scene.budget = { remaining:16384 };
      return scene;
    };
    let scene = create(), frame = 0;
    const duration = scene.preview.every || entry.seconds;
    const { width, height } = Rig.compose(scene, model, options).preview;
    const extent = Math.max(width, height);
    function seek(seconds) {
      if (!Number.isFinite(seconds) || seconds < 0) throw new Error("Invalid time");
      const until = Math.floor(seconds * fps + 1e-8);
      if (until < frame) { scene = create(); frame = 0; }
      while (frame < until) {
        scene.advance(1 / fps);
        frame++;
      }
      const sampled = scene;
      const shown = Rig.compose(sampled, model, options);
      return {
        shown, time: scene.time, span: scene.span,
        draw(render, view, overrides = {}) {
          paint(render, sampled, shown, sheet, sheet.displayFile || entry.particle,
            { ...options, mode: view, ...overrides });
        }
      };
    }
    return { seek, duration, extent, options, seed, fps };
  }
  // Square panels share one blocks-to-pixels scale, each centered on its own subject.
  function synchronize(tracks) {
    const extent = Math.max(...tracks.map(t => t.extent));
    for (const track of tracks) track.options.zoom *= track.extent / extent;
    return Math.max(...tracks.map(t => t.duration));
  }
  return { SCENES, BODY, hex, numbers, sheetOf, loadImages, simulation, paint, timeline, synchronize };
})();
