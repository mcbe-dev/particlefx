const Gif = (() => {
  const CLEAR = 256, END = 257, LARGEST = 4096, SAME = 0;
  const table = new Uint16Array(LARGEST * 256);

  function compress(pixels) {
    const bytes = [];
    let next = END + 1, width = 9, held = 0, count = 0;
    const emit = (code) => {
      held |= code << count;
      count += width;
      for (; count >= 8; count -= 8, held >>>= 8) bytes.push(held & 255);
    };
    table.fill(0);
    emit(CLEAR);
    let prefix = pixels[0];
    for (let i = 1; i < pixels.length; i++) {
      const key = prefix * 256 + pixels[i];
      if (table[key]) {
        prefix = table[key];
        continue;
      }
      emit(prefix);
      prefix = pixels[i];
      if (next < LARGEST) {
        if (next === 1 << width) width++;
        table[key] = next++;
      } else {
        emit(CLEAR);
        table.fill(0);
        next = END + 1;
        width = 9;
      }
    }
    emit(prefix);
    if (next === 1 << width && width < 12) width++;
    emit(END);
    if (count) bytes.push(held & 255);
    return bytes;
  }

  class Film {
    constructor(width, height) {
      Object.assign(this, { width, height, frames: [], ids: new Map(), counts: [] });
    }

    add(data) {
      const frame = new Uint16Array(this.width * this.height), { ids, counts } = this;
      let color = -1, id = 0;
      for (let i = 0; i < frame.length; i++) {
        const here = (data[4 * i] << 16) | (data[4 * i + 1] << 8) | data[4 * i + 2];
        if (here !== color) {
          color = here;
          id = ids.get(color);
          if (id === undefined) {
            if (ids.size > 65000) id = 0;
            else {
              id = ids.size;
              ids.set(color, id);
              counts.push(0);
            }
          }
        }
        counts[id]++;
        frame[i] = id;
      }
      this.frames.push(frame);
    }

    palette() {
      const colors = [...this.ids.keys()].map((color) => [color >> 16, (color >> 8) & 255, color & 255]);
      const kept = colors.map((_, id) => id).sort((a, b) => this.counts[b] - this.counts[a]).slice(0, 255);
      const slots = new Uint8Array(colors.length);
      kept.forEach((id, slot) => { slots[id] = slot + 1; });
      colors.forEach(([r, g, b], id) => {
        if (slots[id]) return;
        let best = Infinity;
        kept.forEach((other, slot) => {
          const [x, y, z] = colors[other], gap = (r - x) ** 2 + (g - y) ** 2 + (b - z) ** 2;
          if (gap < best) [best, slots[id]] = [gap, slot + 1];
        });
      });
      const bytes = new Uint8Array(768);
      kept.forEach((id, slot) => bytes.set(colors[id], 3 * slot + 3));
      return { slots, bytes };
    }

    part(frame, before, slots) {
      const { width, height } = this;
      let left = width, right = -1, top = height, bottom = -1;
      const changed = (i) => !before || slots[frame[i]] !== slots[before[i]];
      for (let i = 0; i < frame.length; i++) {
        if (!changed(i)) continue;
        const x = i % width, y = (i - x) / width;
        if (x < left) left = x;
        if (x > right) right = x;
        if (y < top) top = y;
        bottom = y;
      }
      if (right < 0) left = right = top = bottom = 0;
      const w = right - left + 1, h = bottom - top + 1, pixels = new Uint8Array(w * h);
      for (let i = 0; i < pixels.length; i++) {
        const x = i % w, at = (top + (i - x) / w) * width + left + x;
        pixels[i] = changed(at) ? slots[frame[at]] : SAME;
      }
      return { box: [left, top, w, h], pixels };
    }

    async finish(delay, progress) {
      const { slots, bytes } = this.palette(), word = (value) => [value & 255, value >> 8], text = (value) => [...value].map((c) => c.charCodeAt(0));
      const chunks = [new Uint8Array([...text("GIF89a"), ...word(this.width), ...word(this.height), 0xf7, 0, 0]), bytes,
        new Uint8Array([0x21, 0xff, 11, ...text("NETSCAPE2.0"), 3, 1, 0, 0, 0])];
      for (let i = 0; i < this.frames.length; i++) {
        const { box, pixels } = this.part(this.frames[i], this.frames[i - 1], slots), wait = Math.round((i + 1) * delay) - Math.round(i * delay);
        chunks.push(new Uint8Array([0x21, 0xf9, 4, 5, ...word(wait), SAME, 0, 0x2c, ...box.flatMap(word), 0, 8]));
        const data = compress(pixels);
        for (let at = 0; at < data.length; at += 255) {
          const block = data.slice(at, at + 255);
          chunks.push(new Uint8Array([block.length, ...block]));
        }
        chunks.push(new Uint8Array([0]));
        await progress((i + 1) / this.frames.length);
      }
      chunks.push(new Uint8Array([0x3b]));
      return new Blob(chunks, { type: "image/gif" });
    }
  }

  return { Film };
})();
