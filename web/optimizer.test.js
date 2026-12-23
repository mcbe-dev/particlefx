const test = require("node:test");
const assert = require("node:assert/strict");
const { GifWriter, GifReader } = require("omggif");
const { sameGif, samePixels } = require("./optimizer.js");

function gif(frames, loop = 0) {
  const data = new Uint8Array(2048);
  const writer = new GifWriter(data, 2, 1, { palette: [0, 0xff8040, 0x112233, 0xffffff], loop });
  for (const [delay, pixels, x = 0, disposal = 1] of frames) {
    writer.addFrame(x, 0, pixels.length, 1, pixels, { delay, transparent: 0, disposal });
  }
  return data.slice(0, writer.end());
}

const original = gif([[3, [1, 2]], [4, [0, 0]], [3, [3], 1]]);
test("accepts merged holds and identical composited delta frames", () => {
  assert.ok(sameGif(original, gif([[7, [1, 2]], [3, [1, 3]]]), GifReader));
});

test("rejects transient differences, timing changes, loop changes and missing trailer", () => {
  const frames = [[7, [1, 2]], [3, [1, 3]]];
  for (const changed of [
    gif([[2, [1, 2]], [2, [3, 2]], [3, [1, 2]], [3, [1, 3]]]),
    gif([[6, [1, 2]], [4, [1, 3]]]),
    gif([[7, [1, 2]], [4, [1, 3]]]),
    gif(frames, 1), original.slice(0, -1),
  ]) assert.equal(sameGif(original, changed, GifReader), false);
});

test("unsupported disposal and zero delay reject optimization", () => {
  assert.throws(() => sameGif(original, gif([[7, [1, 2], 0, 2]]), GifReader));
  assert.throws(() => sameGif(original, gif([[0, [1, 2]]]), GifReader));
});

test("RGBA comparison includes alpha and every pixel", () => {
  const a = new Uint8ClampedArray([1, 2, 3, 255, 4, 5, 6, 0]);
  assert.ok(samePixels(a, a.slice()));
  assert.equal(samePixels(a, a.slice(0, 4)), false);
  for (let i = 0; i < a.length; i++) {
    const b = a.slice();
    b[i] ^= 1;
    assert.equal(samePixels(a, b), false);
  }
});
