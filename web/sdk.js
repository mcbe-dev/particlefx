// Minimal browser entry point. No gallery, approved assets or network access.
const ParticleFX = (() => {
  const prefix = "data:image/png;base64,";
  function normalize(input) {
    const children = input?.children ?? [];
    if (!Array.isArray(children) || children.length > 8) throw Error("Supply up to eight flat event children.");
    const ids = new Set(), references = new Set();
    function collect(obj) {
      if (!obj || typeof obj !== "object") return;
      if (obj.particle_effect?.effect) references.add(obj.particle_effect.effect);
      for (const part of Object.values(obj)) collect(part);
    }
    function layer(source) {
      const particle = source?.particle;
      const fx = particle?.particle_effect;
      const id = fx?.description?.identifier;
      if (typeof id !== "string" || !/^[a-z0-9_.-]+:[a-z0-9_.-]+$/.test(id) || ids.has(id))
        throw Error("Missing, invalid or duplicate particle identifier.");
      ids.add(id);
      if (!fx.description.basic_render_parameters?.texture) throw Error("Missing texture reference.");
      const face = fx.components?.["minecraft:particle_appearance_billboard"];
      if (!Array.isArray(face?.size) || face.size.length !== 2 || !face.uv) throw Error("Missing billboard size or UV.");
      if (JSON.stringify(particle).length > 262144) throw Error("Particle JSON exceeds 262144 characters.");
      const png = source.texture?.startsWith(prefix) ? source.texture.slice(prefix.length) : source.texture;
      if (typeof png !== "string" || png.length > 1400000 || !/^iVBORw0KGgo[A-Za-z0-9+/]*={0,2}$/.test(png))
        throw Error("Expected a base64 PNG texture.");
      const bytes = Uint8Array.from(atob(png.slice(0,32)), c => c.charCodeAt(0));
      const header = new DataView(bytes.buffer);
      const width = header.getUint32(16), height = header.getUint32(20);
      if (!width || !height || width > 2048 || height > 4096 || width * height > 1048576)
        throw Error("PNG dimensions exceed preview limits.");
      collect(fx.events);
      return { name:id, particle, texture:prefix + png, width, height };
    }
    const entry = layer(input);
    entry.children = children.map(layer);
    const layers = [entry, ...entry.children];
    const height = layers.reduce((n, e) => n + e.height, 0);
    if (height > 8192 || height * Math.max(...layers.map(e => e.width)) > 4194304) throw Error("Texture atlas too large.");
    for (const id of references) if (!ids.has(id)) throw Error("Missing event child " + id);
    const p = input.preview ?? {};
    const preview = { body:false, variables:{}, every:0, burst:1 };
    for (const [key, value] of Object.entries({ width:4, height:4, floor:0, front:0 })) {
      const n = p[key] ?? value;
      if (!Number.isFinite(n) || Math.abs(n) > 64 || (value && n <= 0)) throw Error("Invalid preview " + key);
      preview[key] = n;
    }
    for (const [key, n] of Object.entries(p.variables ?? {})) {
      if (!/^[a-z][a-z0-9_]*$/.test(key) || !Number.isFinite(n)) throw Error("Expected numeric preview variables.");
      preview.variables[key] = n;
    }
    return { ...entry, external:true, seconds:3, preview };
  }
  async function open(canvas, input, { seed = 42, transparent = false } = {}) {
    const entry = normalize(input);
    const timeline = await Preview.timeline(entry, { seed, model:"none" });
    const render = Stage.create(canvas, true, transparent);
    if (!render) throw Error("WebGL unavailable.");
    return {
      draw(seconds, view = "diagonal") {
        if (!(seconds >= 0 && seconds <= 10) || !["diagonal","front","top","first"].includes(view))
          throw Error("Use a supported camera and a time between zero and ten seconds.");
        const frame = timeline.seek(seconds);
        frame.draw(render, view, { transparent });
        return { time:frame.time, sprites:frame.shown.particles.length };
      }
    };
  }
  return { normalize, open };
})();
if (typeof module !== "undefined") module.exports = ParticleFX;
