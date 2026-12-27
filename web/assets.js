// Read only particle assets. No files leave the browser or touch the filesystem.
const LocalAssets = (() => {
  const limit = 48 * 1024 * 1024;
  const decode = data => new TextDecoder("utf-8", {fatal:true}).decode(data);
  function path(name) {
    const parts = name.replaceAll("\\","/").split("/");
    if (parts.some(s => !s || s === ".." || s === "." || /[:\x00-\x1f]/.test(s)))
      throw Error("Invalid asset path.");
    return parts.join("/");
  }

  async function unpack(data, add) {
    const view = new DataView(data.buffer, data.byteOffset, data.byteLength);
    const u16 = n => view.getUint16(n,true), u32 = n => view.getUint32(n,true);
    let end = data.length - 22;
    while (end >= Math.max(0,data.length - 65557) && u32(end) !== 0x06054b50) end--;
    if (end < Math.max(0,data.length - 65557) || u16(end+4) || u16(end+6) || u16(end+10) > 8192)
      throw Error("Use a standard single-volume ZIP or .mcpack.");
    let cursor = u32(end+16);
    for (let i=0; i<u16(end+10); i++) {
      if (u32(cursor) !== 0x02014b50) throw Error("Invalid ZIP directory.");
      const method = u16(cursor+10), compressed = u32(cursor+20), size = u32(cursor+24);
      const length = u16(cursor+28), local = u32(cursor+42), crc = u32(cursor+16), flags = u16(cursor+8);
      const name = decode(data.subarray(cursor+46,cursor+46+length));
      cursor += 46 + length + u16(cursor+30) + u16(cursor+32);
      if (!/(^|\/)(particles\/.+\.json|textures\/.+\.png)$/i.test(name)) continue;
      if (flags & 1 || ![0,8].includes(method) || u32(local) !== 0x04034b50) throw Error("Unsupported ZIP entry.");
      const start = local + 30 + u16(local+26) + u16(local+28);
      if (start+compressed > data.length || size > 4194304 || (method === 0 && size !== compressed))
        throw Error("Invalid or oversized asset.");
      const chunk = data.subarray(start,start+compressed);
      let bytes = chunk;
      if (method === 8) {
        const reader = new Blob([chunk]).stream().pipeThrough(new DecompressionStream("deflate-raw")).getReader();
        bytes = new Uint8Array(size);
        let n = 0;
        for (;;) {
          const { value, done } = await reader.read();
          if (done) break;
          if (n + value.length > size) { await reader.cancel(); throw Error("ZIP size mismatch."); }
          bytes.set(value, n);
          n += value.length;
        }
        if (n !== size) throw Error("ZIP size mismatch.");
      }
      if (Pack.crc32(bytes) !== crc) throw Error("Damaged asset in archive.");
      add(name,bytes);
    }
  }
  async function read(files) {
    const docs = new Map(), assets = new Map();
    let total = 0;
    const add = (name,data) => {
      name = path(name);
      total += data.length;
      if (total > limit || data.length > 4194304 || assets.size >= 4096) throw Error("Too many or oversized assets.");
      if (assets.has(name)) throw Error("Duplicate file " + name);
      assets.set(name,data);
    };
    if (files.reduce((n,f) => n + f.size, 0) > limit) throw Error("Select up to 48 MiB.");
    for (const file of files) {
      const bytes = new Uint8Array(await file.arrayBuffer());
      if (/\.(zip|mcpack)$/i.test(file.name)) await unpack(bytes, add);
      else if (/\.(json|png)$/i.test(file.name)) add(file.name,bytes);
    }
    for (const [name, data] of assets) if (/\.json$/i.test(name)) {
      const file = JSON.parse(decode(data)), id = file?.particle_effect?.description?.identifier;
      if (!id) continue;
      if (docs.has(id)) throw Error("Duplicate effect " + id);
      docs.set(id, { name, file });
    }
    if (!docs.size) throw Error("Select particle JSON and PNG files together, or a resource pack.");
    function source(id, edited) {
      const layers = new Map(), bundle = new Map();
      function visit(key) {
        if (layers.has(key)) return;
        const doc = docs.get(key);
        if (!doc) throw Error("Missing event child " + key);
        if (layers.size >= 9) throw Error("Too many child effects.");
        const particle = key === id && edited ? edited : doc.file;
        const d = particle?.particle_effect?.description;
        const ref = d?.basic_render_parameters?.texture;
        if (typeof ref !== "string") throw Error("Missing texture reference.");
        const texture = path(ref.replace(/\.png$/i,"") + ".png");
        const file = [...assets.keys()].find(p => p === texture || p.endsWith("/" + texture))
          || (assets.has(texture.split("/").at(-1)) && texture.split("/").at(-1));
        if (!file) throw Error("Missing " + texture);
        const bytes = assets.get(file);
        let binary = "";
        for (let i=0; i<bytes.length; i+=8192) binary += String.fromCharCode(...bytes.subarray(i,i+8192));
        layers.set(key,{ particle, texture:btoa(binary) });
        const json = doc.name.includes("/") ? doc.name.slice(doc.name.lastIndexOf("/particles/")+1) : "particles/" + doc.name;
        if (bundle.has(json)) throw Error("Particle path collision.");
        bundle.set(json,new TextEncoder().encode(JSON.stringify(particle,null,2)));
        bundle.set(texture,bytes);
        function walk(obj) {
          if (!obj || typeof obj !== "object") return;
          if (obj.particle_effect?.effect) visit(obj.particle_effect.effect);
          Object.values(obj).forEach(walk);
        }
        walk(particle.particle_effect.events);
      }
      visit(id);
      const [first,...children] = layers.values();
      return { entry:ParticleFX.normalize({ ...first,children }), bundle };
    }
    return { docs, source };
  }
  return { read };
})();
