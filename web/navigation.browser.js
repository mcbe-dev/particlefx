const assert = require("node:assert/strict");
const test = require("node:test");
const path = require("node:path");

// Serve the built file at a project subpath like GitHub Pages.
const { chromium } = require("playwright-core");

test("category and newest survive history traversal and shared particle links", async (t) => {
  const browser = await chromium.launch();
  t.after(() => browser.close());
  const page = await browser.newPage({ viewport: { width: 390, height: 844 }, reducedMotion: "reduce" });
  const errors = [];
  page.on("pageerror", error => errors.push(error.message));
  const root = "https://example.test/particlefx/";
  await page.route("**/*", route => route.request().url().startsWith(root)
    ? route.fulfill({ path: path.join(__dirname, "../dist/index.html") })
    : route.abort());

  async function check(category, newest) {
    const url = new URL(page.url());
    assert.equal(url.searchParams.get("category"), category === "all" ? null : category);
    assert.equal(url.searchParams.get("sort"), newest ? "newest" : null);
    assert.equal(await page.locator('#groups [aria-pressed="true"]').getAttribute("data-group"), category);
    assert.equal(await page.locator("#newest").getAttribute("aria-pressed"), String(newest));
    assert.ok(await page.evaluate(({ category, newest }) => {
      const expected = PARTICLES.filter(e => category === "all" || e.tags.includes(category));
      const cards = document.querySelectorAll(".tile:not([hidden])");
      return cards.length === expected.length && expected.every((entry, i) =>
        cards[i] === entry.card && (!newest || !i || (expected[i - 1].added ?? Infinity) <= (entry.added ?? Infinity)));
    }, { category, newest }));
  }

  await page.goto(root + "?ref=test");
  await page.click("#groups [data-group=trail]");
  await check("trail", false);
  await page.click("#groups [data-group=trail]"); // No duplicate history entry.
  await page.click("#newest");
  await check("trail", true);
  const list = page.url();
  await page.goBack();
  await check("trail", false);
  await page.goBack();
  await check("all", false);
  await page.goForward();
  await page.goForward();
  await page.reload();
  await check("trail", true);

  await page.locator(".tile:visible").first().click();
  await page.waitForSelector("#sheet[open]");
  const detail = page.url();
  assert.ok(detail.startsWith(list + "#"));
  await page.goBack();
  await page.waitForSelector("#sheet", { state: "hidden" });
  assert.equal(page.url(), list);
  await page.goto("about:blank");
  await page.goto(detail);
  await page.click("#close");
  await check("trail", true);
  await page.click("#groups [data-group=all]");
  await check("all", true);
  await page.click("#newest");
  assert.equal(page.url(), root + "?ref=test");
  assert.deepEqual(errors, []);
});
