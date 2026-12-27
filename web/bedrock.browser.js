const assert = require("node:assert/strict");
const test = require("node:test");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium } = require("playwright-core");

test("Bedrock evidence loads on demand in the public reference tab", async t => {
  const browser = await chromium.launch();
  t.after(() => browser.close());
  const page = await browser.newPage({offline:true, reducedMotion:"reduce"});
  await page.goto(pathToFileURL(path.join(__dirname,"../dist/index.html")).href+"#frost-shatter");
  await page.click('[data-tab="info"]');
  const image = page.locator(".reference figure img");
  await image.scrollIntoViewIfNeeded();
  await image.evaluate(el => el.decode());
  assert.ok(await image.evaluate(el => el.naturalWidth > el.naturalHeight));
  assert.match(await page.textContent(".reference figcaption"),/Bedrock.*WebGL/);
  if (process.env.BENCH_SHOT) await page.screenshot({path:process.env.BENCH_SHOT});
});
