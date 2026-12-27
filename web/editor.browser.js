const assert = require("node:assert/strict");
const test = require("node:test");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const { execFileSync } = require("node:child_process");
const { chromium } = require("playwright-core");

test("private JSON and pack editing, event resolution and asset-only export", async t => {
  const browser = await chromium.launch({args:["--enable-unsafe-swiftshader"]});
  t.after(() => browser.close());
  const page = await browser.newPage({viewport:{width:390,height:844},reducedMotion:"reduce"});
  page.setDefaultTimeout(18000);
  const errors = [];
  page.on("pageerror",e => errors.push(e.message));
  await page.route("https://**", route => route.abort());
  await page.goto(pathToFileURL(path.join(__dirname,"../dist/index.html")).href);
  await page.click("#editorOpen");
  const zip = execFileSync("python", ["-c", [
    "import sys,io,zipfile",
    "sys.path.insert(0,'skills/minecraft-particle/tools')",
    "import packs",
    "stream=io.BytesIO()",
    "with zipfile.ZipFile(io.BytesIO(packs.archive(packs.selection(['verdant_reap']),'custom'))) as a, zipfile.ZipFile(stream,'w',zipfile.ZIP_DEFLATED) as b:",
    "    for name in a.namelist(): b.writestr('rp/'+name,a.read(name))",
    "sys.stdout.buffer.write(stream.getvalue())"
  ].join("\n")], {cwd:path.resolve(__dirname,"..")});
  await page.setInputFiles("#editInput",{name:"demo.mcpack",mimeType:"application/zip",buffer:zip});
  await page.waitForSelector("#editSave:enabled");
  const choose = page.locator("#editPick");
  assert.equal(await choose.locator("option").count(),2);
  await choose.selectOption("custom:verdant_reap");
  await page.waitForSelector("#editSave:enabled");
  const text = await page.inputValue("#editJSON");
  await page.fill("#editJSON","{");
  await page.waitForSelector('#editStatus[data-error=true]');
  assert.ok(await page.isDisabled("#editSave"));
  const doc = JSON.parse(text);
  doc.particle_effect.components["minecraft:particle_appearance_billboard"].size = [0.24,0.24];
  doc.particle_effect.components["minecraft:unknown"] = {};
  await page.fill("#editJSON",JSON.stringify(doc,null,2));
  await page.waitForFunction(() => document.querySelector("#editStatus").textContent.includes("Unsupported"));
  assert.ok(await page.evaluate(() => document.querySelector("#editor").scrollWidth <= document.querySelector("#editor").clientWidth));
  await page.setViewportSize({width:1210,height:840});
  if (process.env.EDIT_SHOT) await page.screenshot({path:process.env.EDIT_SHOT});
  const [file] = await Promise.all([page.waitForEvent("download"),page.click("#editSave")]);
  execFileSync("python",["-c",[
    "import sys,zipfile",
    "with zipfile.ZipFile(sys.argv[1]) as z:",
    "    assert len(z.namelist())==4 and z.testzip() is None",
    "    assert b'minecraft:unknown' in z.read('particles/custom/verdant_reap.json')",
    "    assert 'textures/particle/custom/verdant_return.png' in z.namelist()"
  ].join("\n"),await file.path()]);
  const pair = await page.evaluate(() => {
    const e = PARTICLES.find(e => e.name === "flame");
    return [JSON.stringify(e.particle), e.texture.split(",")[1]];
  });
  await page.setInputFiles("#editInput",[
    {name:"flame.json",mimeType:"application/json",buffer:Buffer.from(pair[0])},
    {name:"flame.png",mimeType:"image/png",buffer:Buffer.from(pair[1],"base64")}
  ]);
  await page.waitForSelector("#editSave:enabled");
  assert.equal(await choose.inputValue(),"mcfx:flame");
  await page.click("#editorClose");
  assert.equal(await page.inputValue("#editJSON"),"");
  assert.deepEqual(errors,[]);
});
