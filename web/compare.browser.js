const assert = require("node:assert/strict");
const test = require("node:test");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium } = require("playwright-core");

test("compare across searches, scrub, inspect textures and return to the shelf", async t => {
  const browser = await chromium.launch();
  t.after(() => browser.close());
  const page = await browser.newPage({viewport:{width:360, height:800}, reducedMotion:"reduce"});
  const errors = [];
  page.on("pageerror", err => errors.push(err.message));
  page.setDefaultTimeout(6500);
  await page.route("https://**", route => route.abort());
  await page.goto(pathToFileURL(path.resolve(__dirname, "../dist/index.html")).href);
  await page.click("#compareMode");
  const first = page.locator(".tile:visible").first();
  for (const id of ["gale_cut", "claw_rend", "twin_shackle", "flame"]) {
    await page.fill("#search", "mcfx:" + id);
    await first.click();
  }
  assert.equal(await page.locator("#picks button").count(), 4);
  await page.fill("#search", "mcfx:diver_exhale");
  assert.ok(await first.isDisabled());
  await page.click("#compareOpen");
  await page.waitForSelector("#comparisonGrid canvas");
  assert.equal(await page.locator("#comparisonGrid canvas").count(), 4);
  assert.equal(await page.textContent("#comparePlay"), "Play");
  await page.fill("#compareTime", "0.28");
  assert.equal(await page.textContent("#compareClock"), "0.28 s");
  await page.selectOption("#compareAngle","front");
  const fits = () => page.evaluate(() => ["comparison","comparisonGrid"].every(id => {
    const el = document.getElementById(id);
    return el.scrollWidth <= el.clientWidth + 1;
  }));
  assert.ok(await fits());
  await page.click("#compareTextures");
  assert.equal(await page.locator("#comparisonGrid img:visible").count(), 5);
  await page.click("#compareTextures");
  await page.click("#compareReplay");
  await page.waitForFunction(() => document.getElementById("compareTime").valueAsNumber > 0.05);
  await page.click("#comparePlay");
  await page.keyboard.press("Escape");
  await page.locator("#picks button").last().click();
  await page.locator("#picks button").last().click();
  await page.setViewportSize({width:1240,height:850});
  await page.click("#compareOpen");
  await page.waitForSelector("#comparisonGrid canvas");
  assert.ok(await fits());
  await page.click("#compareClose");
  await page.click("#compareExit");
  assert.equal(await page.inputValue("#search"), "mcfx:diver_exhale");
  await first.click();
  await page.waitForSelector("#sheet[open]");
  assert.deepEqual(errors, []);
});
