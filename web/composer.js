// A scene stores approved IDs and finite parameters, never executable source.
const Composer = (() => {
  const format = "particlefx.scene/1";
  const limits = { start:[0, 15], x:[-16, 16], y:[-16, 16], z:[-16, 16], size:[0.1, 4], life:[0.1, 4] };
  const layer = id => ({ id, start:0, x:0, y:0, z:0, size:1, life:1, tint:null });

  function parse(value, catalog) {
    if (value?.format !== format || !Array.isArray(value.layers) || !value.layers.length || value.layers.length > 4)
      throw Error("Choose a ParticleFX scene with 1–4 layers.");
    const layers = value.layers.map(raw => {
      if (!catalog.has(raw?.id)) throw Error("Unknown effect in scene.");
      const defaults = layer(raw.id);
      for (const key of Object.keys(raw)) if (!Object.hasOwn(defaults, key)) throw Error("Unknown layer field.");
      const row = { ...defaults, ...raw };
      for (const [key, [lo, hi]] of Object.entries(limits)) {
        if (!Number.isFinite(row[key]) || row[key] < lo || row[key] > hi)
          throw Error(key + " must be between " + lo + " and " + hi + ".");
      }
      if (row.tint !== null && (typeof row.tint !== "string" || !/^#[a-f0-9]{6}$/i.test(row.tint)))
        throw Error("Use a six-digit hex color.");
      return row;
    });
    return { format, layers };
  }

  function tune(entry, row, engine) {
    const adapt = e => ({ ...e, particle:engine.tune(e.particle, row) });
    return { ...adapt(entry), children:(entry.children || []).map(adapt),
      preview:{ ...entry.preview, every:0 } };
  }

  async function compile(scene, catalog) {
    const tracks = await Promise.all(scene.layers.map(async (row,i) => {
      const source = catalog.get(row.id);
      await Preview.loadImages(source);
      const entry = tune(source, row, Engine);
      const track = await Preview.timeline(entry, { seed:42 + i });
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
  return { format, layer, limits, parse, compile, tune };
})();
if (typeof module !== "undefined") module.exports = Composer;
