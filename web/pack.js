// The browser and CLI export the same approved scene and its event dependencies.
const Pack = (() => {
  const encoder = new TextEncoder();
  const json = value => JSON.stringify(value, null, 2) + "\n";
  function build(scene, catalog, namespace, notice, composer, engine, rig) {
    if (!/^[a-z][a-z0-9_]{0,31}$/.test(namespace) || namespace === "minecraft")
      throw Error("Use a lowercase namespace starting with a letter, up to 32 characters. Minecraft is reserved.");
    const files = new Map(), used = new Map(), samples = [];
    const add = (name, value) => {
      if (files.has(name)) throw Error("Duplicate path " + name);
      files.set(name, typeof value === "string" ? encoder.encode(value) : value);
    };
    const uuid = () => crypto.randomUUID();
    const common = { version:[1,0,0] };
    add("manifest.json", json({ format_version:2, header:{ ...common, uuid:uuid(), name:"ParticleFX · " + namespace,
      description:"CC0 particle effects", min_engine_version:[1,21,90] },
      modules:[{ ...common, type:"resources", uuid:uuid() }] }));
    add("ParticleFX-CC0.txt", notice);
    add("particle-scene.json", json(scene));
    const lines = ["ParticleFX · CC0 1.0", "", "Activate this resource pack and enable commands for testing.",
      "For a timed scene copy examples/ into a behavior pack. Scripts are not activated by this resource pack.",
      "The scene JSON uses original ParticleFX IDs for reimport. Layer numbers indicate cast order in the file.", ""];
    scene.layers.forEach((row, i) => {
      const source = catalog.get(row.id);
      const root = composer.tune(source, row, engine);
      const layers = [root, ...root.children], ids = new Map();
      for (const layer of layers) {
        const old = layer.particle.particle_effect.description.identifier;
        if (!/^mcfx:[a-z0-9_]+$/.test(old) || ids.has(old)) throw Error("Invalid or duplicate identifier " + old);
        const suffix = old.slice(5);
        // Different tunings of a shared child must never overwrite one another.
        const local = used.has(suffix) ? suffix + "_layer" + (i+1) : suffix;
        if (used.has(local)) throw Error("Identifier collision " + local);
        used.set(local, old);
        ids.set(old, namespace + ":" + local);
      }
      function rewrite(node) {
        if (!node || typeof node !== "object") return;
        if (typeof node.effect === "string" && node.effect.startsWith("mcfx:")) {
          if (!ids.has(node.effect)) throw Error("Missing event dependency " + node.effect);
          node.effect = ids.get(node.effect);
        }
        for (const value of Object.values(node)) rewrite(value);
      }
      for (const layer of layers) {
        const effect = layer.particle.particle_effect, d = effect.description;
        d.identifier = ids.get(d.identifier);
        const path = d.identifier.replace(":", "/");
        d.basic_render_parameters.texture = "textures/particle/" + path;
        rewrite(effect.events);
        add("particles/" + path + ".json", json(layer.particle));
        add(d.basic_render_parameters.texture + ".png", composer.textureBytes(layer, row));
      }
      const id = root.particle.particle_effect.description.identifier, preview = root.preview;
      lines.push((i+1) + ". " + id + " at " + row.start + " s");
      if (root.technique) {
        const path = "examples/layer" + (i+1) + ".js";
        add(path, "// SPDX-License-Identifier: CC0-1.0\n" + rig.script(root.technique, id));
        lines.push("Driver " + path + " exports cast(source, target).");
      }
      if (rig.requiresScript(root.technique)) {
        lines.push("Requires the driver. Supply live source and target entities.");
        samples.push(null);
      } else {
        lines.push("/particle " + id + " ~ ~ ~");
        samples.push({ id, tick:Math.round(row.start * 20), x:row.x, y:row.y + preview.floor,
          z:row.z + (preview.front || 0), count:preview.burst || 1, variables:preview.variables, every:row.every });
      }
    });
    if (samples.every(Boolean)) {
      lines.push("", "Import cast from examples/scene.js and call cast(dimension, origin).",
        "Offsets include preview placement. Script timers round to ticks. Expressions use supplied numeric overrides.");
      const end = Math.max(...scene.layers.map(row =>
        row.start + catalog.get(row.id).seconds * Math.max(1,row.life)));
      const casts = samples.flatMap(sample => {
        const repeat = Math.round(sample.every * 20), all = [sample];
        for (let tick = sample.tick + repeat; repeat && tick < Math.round(end * 20); tick += repeat)
          all.push({ ...sample, tick });
        return all;
      });
      add("examples/scene.js", sceneScript(casts));
    } else lines.push("", "For mixed scenes call the drivers at the listed times. No automatic target selection is included.");
    add("README.txt", lines.join("\n") + "\n");
    return files;
  }
  function sceneScript(samples) {
    return '// SPDX-License-Identifier: CC0-1.0\nimport { system, MolangVariableMap } from "@minecraft/server";\n' +
      "const layers = " + json(samples) + ";\n" +
      'export function cast(dimension, origin, overrides = {}) {\n' +
      '  for (const layer of layers) {\n' +
      '    const point = {x:origin.x + layer.x, y:origin.y + layer.y, z:origin.z + layer.z};\n' +
      '    const spawn = () => {\n' +
      '      const map = new MolangVariableMap();\n' +
      '      for (const [key, value] of Object.entries({...layer.variables, ...overrides})) {\n' +
      '        if (Number.isFinite(value)) map.setFloat("variable." + key, value);\n' +
      '      }\n' +
      '      for (let i = 0; i < layer.count; i++) dimension.spawnParticle(layer.id, point, map);\n' +
      '    };\n' +
      '    if (layer.tick) system.runTimeout(spawn, layer.tick);\n' +
      '    else spawn();\n' +
      '  }\n}\n';
  }
  function crc32(bytes) {
    let crc = -1;
    for (const byte of bytes) {
      crc ^= byte;
      for (let i = 0; i < 8; i++) crc = (crc >>> 1) ^ (crc & 1 ? 0xedb88320 : 0);
    }
    return ~crc >>> 0;
  }
  function zip(files) {
    const records = [], directory = [];
    let cursor = 0;
    const u16 = n => [n & 255, n >>> 8 & 255];
    const u32 = n => [...u16(n), ...u16(n >>> 16)];
    function add(path, bytes) {
      const filename = encoder.encode(path);
      const fields = [20, 0, 0, 8, 0, 0, 0, 0, 33, 0, ...u32(crc32(bytes)),
        ...u32(bytes.length), ...u32(bytes.length), ...u16(filename.length), 0, 0];
      const header = new Uint8Array([80, 75, 3, 4, ...fields, ...filename]);
      records.push(header, bytes);
      directory.push(new Uint8Array([80, 75, 1, 2, 20, 0, ...fields,
        ...Array(10).fill(0), ...u32(cursor), ...filename]));
      cursor += header.length + bytes.length;
    }
    for (const [path, bytes] of files) add(path, bytes);
    const count = u16(directory.length), length = directory.reduce((size, block) => size + block.length, 0);
    const end = new Uint8Array([80, 75, 5, 6, 0, 0, 0, 0, ...count, ...count, ...u32(length), ...u32(cursor), 0, 0]);
    return new Blob([...records, ...directory, end], { type: "application/zip" });
  }

  return { build, zip, crc32 };
})();
if (typeof module !== "undefined") module.exports = Pack;
