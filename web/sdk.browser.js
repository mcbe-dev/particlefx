const { chromium } = require("playwright-core");
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const { execFileSync } = require("node:child_process");

test("standalone SDK draws a Bedrock file and its event child offline", async t => {
  const browser = await chromium.launch({ args:["--enable-unsafe-swiftshader"] });
  t.after(() => browser.close());
  const page = await browser.newPage({ offline:true });
  const source = JSON.parse(execFileSync("python", ["-c",
    "import json,sys;sys.path.insert(0,'skills/minecraft-particle/tools');import packs;print(json.dumps(packs.entry('verdant_reap')))"],
    { cwd:path.join(__dirname,".."), encoding:"utf8" }));
  await page.addScriptTag({ path:path.join(__dirname,"../dist/particlefx.js") });
  const result = await page.evaluate(async input => {
    const canvas = document.createElement("canvas");
    canvas.width = canvas.height = 256;
    const clip = await ParticleFX.open(canvas, input, { seed:42, transparent:true });
    const a = clip.draw(0.35);
    const image = canvas.toDataURL();
    clip.draw(1.2,"front");
    clip.draw(0.35);
    return [a.sprites, image === canvas.toDataURL(), typeof PARTICLES, typeof Engine];
  }, source);
  assert.ok(result[0] > 0);
  assert.deepEqual(result.slice(1),[true,"undefined","undefined"]);
  await assert.rejects(page.evaluate(async input => {
    input.particle.particle_effect.components["minecraft:emitter_rate_instant"] = { num_particles:1e12 };
    (await ParticleFX.open(document.createElement("canvas"),input)).draw(0.25);
  },source),/budget exceeded/);
});
