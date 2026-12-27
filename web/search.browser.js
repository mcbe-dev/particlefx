const assert = require("node:assert/strict");
const test = require("node:test");
const fs = require("node:fs/promises");
const { execFileSync } = require("node:child_process");
const path = require("node:path");
const { chromium } = require("playwright-core");

test("search, facets, reference details and shared result links", async t => {
  const browser = await chromium.launch();
  t.after(() => browser.close());
  const page = await browser.newPage({ viewport:{ width:390, height:844 }, reducedMotion:"reduce" });
  page.setDefaultTimeout(5000);
  const errors = [];
  page.on("pageerror", e => errors.push(e.message));
  const root = "https://example.test/particlefx/";
  await page.route("**/*", route => route.request().url().startsWith(root)
    ? route.fulfill({ path:path.join(__dirname, "../dist/index.html") }) : route.abort());
  // Exercise manual copying even on browsers which allow clipboard writes by default.
  await page.addInitScript(() => Object.defineProperty(navigator, "clipboard", { value: undefined }));
  await page.goto(root);
  assert.equal(await page.locator("html").getAttribute("lang"), "en");
  const first = page.locator(".tile:visible").first();
  await page.fill("#search", "초록색 회복 장판");
  await page.waitForSelector("#partial:not([hidden])");
  assert.equal(await first.locator("span").textContent(), "Healing Field");
  assert.equal(new URL(page.url()).searchParams.get("q"), "초록색 회복 장판");
  await page.reload();
  assert.equal(await page.inputValue("#search"), "초록색 회복 장판");
  await page.click("#clear");
  await page.click("#filters");
  const choose = async (field, key) => {
    const group = page.locator('details[data-field="' + field + '"]');
    await group.locator("summary").click();
    await group.locator('[data-key="' + key + '"]').click();
    await group.locator("summary").click();
  };
  const entries = require("../dist/catalog.json").entries;
  const expected = (...conditions) => entries.filter(e => conditions.every(([f,k]) => e.metadata[f].includes(k))).length;
  await choose("purpose","healing");
  assert.equal(await page.locator(".tile:visible").count(), expected(["purpose","healing"]));
  await choose("placement","ground");
  assert.equal(await page.locator(".tile:visible").count(), expected(["purpose","healing"],["placement","ground"]));
  await choose("color","green");
  await choose("placement","ground");
  await choose("placement","area");
  assert.equal(await page.locator(".tile:visible").count(), expected(["purpose","healing"],["color","green"],["placement","area"]));
  await page.click("#filters");
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  const list = page.url();
  await page.locator(".tile:visible").filter({hasText:"Healing Field"}).click();
  await page.click('[data-tab="info"]');
  assert.ok((await page.textContent(".reference")).includes("1.26.71"));
  await page.click(".reference details summary");
  assert.match(await page.textContent(".reference pre"), /v\.floor/);
  assert.ok((await page.getByRole("link", { name:"Recipe", exact:true }).getAttribute("href")).endsWith("/healing_field.py"));
  await page.getByText("Copy for AI", {exact:true}).click();
  const payload = JSON.parse(await page.inputValue(".reference textarea"));
  const { recipe, preview, guide, ...record } = payload;
  assert.deepEqual(guide, require("../dist/taxonomy.json").guides.floor);
  assert.deepEqual(record, entries.find(e => e.id === "healing_field"));
  assert.equal(payload.particle_license,"CC0-1.0");
  assert.equal(payload.identifier,"mcfx:healing_field");
  assert.equal(payload.preview,page.url());
  await page.getByText("All similar", {exact:true}).click();
  assert.equal(new URL(page.url()).searchParams.get("similar"), "healing_field");
  assert.notEqual(await first.locator("span").textContent(), "Healing Field");
  await page.selectOption('[aria-label="Compare by"]', "motion");
  assert.equal(new URL(page.url()).searchParams.get("by"), "motion");
  await page.reload();
  assert.equal(await page.inputValue('[aria-label="Compare by"]'), "motion");
  await page.goBack();
  await page.waitForFunction(() => !location.search.includes("by="));
  await page.goBack();
  await page.waitForSelector("#sheet[open]");
  await page.click("#close");
  await page.waitForSelector("#sheet", {state:"hidden"});
  assert.equal(page.url(), list);
  await page.setViewportSize({width:1200,height:850});
  await page.reload();
  assert.equal(await page.locator(".tile:visible").count(), expected(["purpose","healing"],["color","green"],["placement","area"]));
  await page.click("#clear");
  await page.fill("#search","mcfx:gale_cut");
  await first.click();
  await page.click('[data-tab="info"]');
  await page.click('.reference [title="shape:slash"]');
  assert.equal(new URL(page.url()).searchParams.get("shape"),"slash");
  assert.equal(await page.locator(".tile:visible").count(),expected(["shape","slash"]));
  await page.fill("#search","purpose:healing");
  assert.ok(await page.isVisible("#none"));
  assert.deepEqual(errors, []);
});

test("the particle ZIP and script carry the CC0 notice", async t => {
  const browser = await chromium.launch();
  t.after(() => browser.close());
  const page = await browser.newPage({viewport:{width:360,height:800}});
  page.setDefaultTimeout(6000);
  await page.route("https://**", route => route.abort());
  const url = require("node:url").pathToFileURL(path.join(__dirname, "../dist/index.html"));
  await page.goto(url.href + "#twin-shackle");
  await page.click('[data-tab="files"]');
  assert.match(await page.textContent(".usage"), /CC0 1.0.*MIT/);
  async function download(action) {
    const [file] = await Promise.all([page.waitForEvent("download"),
      page.click('[data-action="' + action + '"]:visible')]);
    return file.path();
  }
  const script = await fs.readFile(await download("script"), "utf8");
  assert.match(script, /^\/\/ SPDX-License-Identifier: CC0-1\.0/);
  assert.match(script, /mcfx:twin_shackle/);
  execFileSync("python", ["-c", [
    "import json, sys, zipfile",
    "with zipfile.ZipFile(sys.argv[1]) as z:",
    "    assert z.testzip() is None",
    "    assert b'CC0-1.0' in z.read('ParticleFX-CC0.txt')",
    "    for name in ('twin_shackle', 'chain_bind'):",
    "        doc = json.loads(z.read('particles/mcfx/' + name + '.json'))",
    "        assert doc['particle_effect']['description']['identifier'] == 'mcfx:' + name",
    "        assert z.read('textures/particle/mcfx/' + name + '.png').startswith(bytes.fromhex('89504e47'))"
  ].join("\n"), await download("bundle")]);
});
