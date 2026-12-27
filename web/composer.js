// A scene stores approved IDs and finite parameters, never executable source.
const Composer = (() => {
  const format = "particlefx.scene/1";
  const limits = { start:[0,15], x:[-16,16], y:[-16,16], z:[-16,16], size:[0.1,4], life:[0.1,4],
    amount:[0.25,4], speed:[0.25,3], spread:[0,3], lift:[-4,4], every:[0.1,10],
    hue:[-180,180], saturation:[0,2], light:[0.4,1.6], span:[0.5,12], pointSpeed:[0.5,3] };
  const layer = id => ({ id, start:0, x:0, y:0, z:0, size:1, life:1, amount:1, speed:1, spread:1, lift:0,
    every:0, hue:0, saturation:1, light:1, tint:null, colors:{}, model:"auto", path:null, span:4, pointSpeed:1 });
  const hex = (...rgb) => "#" + rgb.map(n => Math.round(n).toString(16).padStart(2,"0")).join("");
  const numbers = code => [1,3,5].map(i => parseInt(code.slice(i,i+2),16));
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
  function shade(code, settings) {
    if (settings.colors?.[code]) return settings.colors[code];
    if (settings.hue === 0 && settings.saturation === 1 && settings.light === 1) return code;
    const [h, s, l] = toHsl(...numbers(code));
    return hex(...fromHsl((h + settings.hue + 360) % 360, Math.min(1, s * settings.saturation), Math.min(1, l * settings.light)));
  }

  function recolor(row) {
    return row.hue || row.light !== 1 || row.saturation !== 1 || Object.keys(row.colors).length
      ? code => shade(code, row) : null;
  }

  function textureBytes(entry, row) {
    const map = recolor(row);
    const bytes = Uint8Array.from(atob(entry.texture.split(",")[1]), c => c.charCodeAt(0));
    if (!map) return bytes;
    if (typeof document !== "undefined") {
      const canvas = Preview.sheetOf({ image:entry.image }, map).canvas;
      return Uint8Array.from(atob(canvas.toDataURL().split(",")[1]), c => c.charCodeAt(0));
    }
    const { PNG } = require("pngjs");
    const image = PNG.sync.read(Buffer.from(bytes));
    for (let i = 0; i < image.data.length; i += 4) {
      if (image.data[i+3]) image.data.set(numbers(map(hex(...image.data.subarray(i,i+3)))),i);
    }
    return PNG.sync.write(image);
  }

  function parse(value, catalog) {
    if (value?.format !== format || !Array.isArray(value.layers) || !value.layers.length || value.layers.length > 4)
      throw Error("Choose a ParticleFX scene with 1–4 layers.");
    const layers = value.layers.map(raw => {
      if (!catalog.has(raw?.id)) throw Error("Unknown effect in scene.");
      const defaults = layer(raw.id);
      for (const key of Object.keys(raw)) if (!Object.hasOwn(defaults, key)) throw Error("Unknown layer field.");
      const row = { ...defaults, ...raw };
      for (const [key, [lo, hi]] of Object.entries(limits)) {
        if (key === "every" && row.every === 0) continue;
        if (!Number.isFinite(row[key]) || row[key] < lo || row[key] > hi)
          throw Error(key + " must be between " + lo + " and " + hi + ".");
      }
      if (row.tint !== null && (typeof row.tint !== "string" || !/^#[a-f0-9]{6}$/i.test(row.tint)))
        throw Error("Use a six-digit hex color.");
      if (!row.colors || Array.isArray(row.colors) || typeof row.colors !== "object" || Object.keys(row.colors).length > 12 ||
          !Object.entries(row.colors).every(pair => pair.every(c => typeof c === "string" && /^#[0-9a-f]{6}$/i.test(c))))
        throw Error("Use up to twelve original and replacement hex colors.");
      row.colors = Object.fromEntries(Object.entries(row.colors).map(([k,v]) => [k.toLowerCase(),v]));
      if (!["auto","player","none","one","two"].includes(row.model) ||
          ![null,"wave","orbit","still","pulse","slide"].includes(row.path)) throw Error("Invalid preview target.");
      return row;
    });
    return { format, layers };
  }

  function particle(entry, settings, engine) {
    const file = engine.tune(entry.particle, settings);
    if (["grapple", "tether", "shackle"].includes(entry.technique)) {
      const face = "minecraft:particle_appearance_billboard";
      file.particle_effect.components[face].size[0] = entry.particle.particle_effect.components[face].size[0];
    }
    return file;
  }

  function tune(entry, row, engine) {
    const adapt = e => ({ ...e, particle:particle(e, row, engine) });
    return { ...adapt(entry), children:(entry.children || []).map(adapt),
      preview:{ ...entry.preview, every:row.every } };
  }

  async function compile(scene, catalog) {
    const tracks = await Promise.all(scene.layers.map(async (row,i) => {
      const source = catalog.get(row.id);
      await Preview.loadImages(source);
      const entry = tune(source, row, Engine);
      const track = await Preview.timeline(entry, { ...row, recolor:recolor(row), seed:42 + i });
      return { row, track, entry };
    }));
    const span = Math.max(...tracks.map(({ track, row }) =>
      track.extent + 2 * Math.max(Math.abs(row.x), Math.abs(row.y), Math.abs(row.z))));
    const duration = Math.max(...tracks.map(({ row, track, entry }) =>
      row.start + Math.max(track.duration, entry.seconds * Math.max(1, row.life))));
    function draw(render, time, angle) {
      return tracks.map(({ row, track }, i) => {
        const frame = track.seek(Math.max(0, time - row.start));
        const shown = frame.shown;
        shown.preview = { ...shown.preview, width:span, height:span, focus:[0, 1, 0] };
        shown.particles = time < row.start ? [] : shown.particles.map(p => ({
          ...p, position:[p.position[0] + row.x, p.position[1] + row.y, p.position[2] + row.z]
        }));
        frame.draw(render, angle, { hideModel:true, overlay:i > 0 });
        return shown.particles.length;
      });
    }
    return { draw, duration };
  }
  return { format, layer, limits, parse, compile, tune, shade, fromHsl, particle, textureBytes };
})();
if (typeof module !== "undefined") module.exports = Composer;
