const assert = require("node:assert/strict");
const test = require("node:test");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium } = require("playwright-core");

test("compose timed layers, save edits and validate imported scenes", async t => {
  const browser = await chromium.launch({ args:["--enable-unsafe-swiftshader"] });
  t.after(() => browser.close());
  const page = await browser.newPage({ viewport:{ width:380, height:820 }, reducedMotion:"reduce" });
  const errors = [];
  page.on("pageerror", e => errors.push(e.message));
  page.setDefaultTimeout(10000);
  await page.route("https://**", route => route.abort());
  await page.goto(pathToFileURL(path.resolve(__dirname,"../dist/index.html")).href);
  await page.click("#compareMode");
  for (const name of ["gale_cut", "healing_field"]) {
    await page.fill("#search", "mcfx:" + name);
    await page.click(".tile:visible");
  }
  await page.click("#composeOpen");
  await page.waitForSelector("#sceneRows legend");
  assert.equal(await page.locator("#sceneRows legend").count(),2);
  const input = page.locator('#sceneRows [name=start]').last();
  await input.fill("1.2");
  await input.blur();
  await page.waitForFunction(() => document.querySelector("#sceneCount").value.endsWith("+ 0 sprites"));
  const [file] = await Promise.all([page.waitForEvent("download"), page.click("#sceneSave")]);
  const data = JSON.parse(await require("node:fs/promises").readFile(await file.path(),"utf8"));
  assert.equal(data.layers[1].start,1.2);
  const load = obj => page.setInputFiles("#sceneLoad", { name:"test.json", mimeType:"application/json",
    buffer:Buffer.from(JSON.stringify(obj)) });
  await load({format:data.format,layers:[{id:"unapproved"}]});
  await page.waitForFunction(() => document.querySelector("#sceneStatus").textContent.includes("Unknown"));
  assert.equal(await page.locator("#sceneRows legend").count(),2);
  data.layers[1].start = 0;
  await load(data);
  await page.waitForFunction(() => /\+ [1-9]/.test(document.querySelector("#sceneCount").value));
  assert.ok(await page.evaluate(() => document.querySelector("#studio").scrollWidth <= document.querySelector("#studio").clientWidth));
  await page.setViewportSize({ width:1180,height:840 });
  await page.selectOption("#sceneAngle","front");
  if (process.env.SCENE_SHOT) await page.screenshot({path:process.env.SCENE_SHOT});
  await page.fill("#namespace","minecraft");
  await page.click("#scenePack");
  assert.match(await page.textContent("#sceneStatus"), /reserved/);
  await page.fill("#namespace","example");
  const [pack] = await Promise.all([page.waitForEvent("download"), page.click("#scenePack")]);
  assert.equal(pack.suggestedFilename(), "example.mcpack");
  await page.click("#sceneClose");
  await page.click("#composeOpen");
  assert.equal(await page.inputValue('#sceneRows fieldset:last-child [name=start]'),"0");
  assert.deepEqual(errors,[]);
});
