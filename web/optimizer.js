// One classic worker per export. Terminating it releases the decoder and WASM heaps.
function samePixels(a, b) {
  if (a.byteLength !== b.byteLength) return false;
  const x = new Uint32Array(a.buffer, a.byteOffset, a.byteLength / 4);
  const y = new Uint32Array(b.buffer, b.byteOffset, b.byteLength / 4);
  for (let i = 0; i < x.length; i++) if (x[i] !== y[i]) return false;
  return true;
}

async function readPng(blob) {
  const image = await createImageBitmap(blob, { colorSpaceConversion: "none" });
  try {
    const canvas = new OffscreenCanvas(image.width, image.height);
    const context = canvas.getContext("2d");
    context.drawImage(image, 0, 0);
    return context.getImageData(0, 0, image.width, image.height);
  } finally {
    image.close();
  }
}

async function samePng(a, b) {
  const left = await readPng(a), right = await readPng(b);
  return left.width === right.width && left.height === right.height && samePixels(left.data, right.data);
}

function playback(reader) {
  const rgba = new Uint8Array(reader.width * reader.height * 4);
  let index = 0, end = 0;
  return {
    rgba,
    until(time) {
      if (time < end) return end;
      if (index === reader.numFrames()) return null;
      const frame = reader.frameInfo(index);
      // Film emits keep-previous frames. Reject other disposal modes rather than
      // guess the decoder's background colour or allocate more full-size buffers.
      if (frame.disposal > 1 || !frame.delay || frame.x + frame.width > reader.width ||
          frame.y + frame.height > reader.height) throw new Error("Unsupported frame");
      reader.decodeAndBlitFrameRGBA(index++, rgba);
      end += frame.delay;
      return end;
    },
  };
}

function sameGif(a, b, Reader) {
  if (a.at(-1) !== 0x3b || b.at(-1) !== 0x3b) return false;
  const left = new Reader(a), right = new Reader(b);
  if (!left.numFrames() || left.width !== right.width || left.height !== right.height ||
      left.loopCount() !== right.loopCount()) return false;
  const x = playback(left), y = playback(right);
  // Compare every change on either timeline, even for fractional fps and merged holds.
  for (let time = 0; ; ) {
    const p = x.until(time), q = y.until(time);
    if (p === null || q === null) return p === q;
    if (!samePixels(x.rgba, y.rgba)) return false;
    time = Math.min(p, q);
  }
}

async function optimize(original) {
  const input = new Uint8Array(await original.arrayBuffer());
  if (original.type === "image/png") {
    const oxi = await import("./squoosh_oxipng.js");
    await oxi.default();
    const bytes = oxi.optimise(input, 2, false, false);
    if (!bytes.length || bytes.length >= original.size) return null;
    const result = new Blob([bytes], { type: original.type });
    return await samePng(original, result) ? result : null;
  }
  if (original.type !== "image/gif") return null;
  const { default: gifsicle } = await import("./gifsicle.min.js");
  // The 1.5.19 wrapper checks instanceof Element, which does not exist in workers.
  // We pass only arrays and a Blob to the command wrapper.
  gifsicle.tool.testType = value => Object.prototype.toString.call(value).slice(8, -1).toLowerCase();
  const [result] = await gifsicle.run({
    input: [{ file: original, name: "in.gif" }],
    command: ["-O3 --careful in.gif -o /out/result.gif"],
  });
  if (!result.size || result.size >= original.size) return null;
  importScripts("./omggif.js");
  return sameGif(input, new Uint8Array(await result.arrayBuffer()), GifReader) ? result : null;
}

if (typeof module !== "undefined") module.exports = { sameGif, samePixels };
else self.onmessage = async ({ data }) => {
  try {
    self.postMessage(await optimize(data));
  } catch {
    self.postMessage(null);
  }
};
