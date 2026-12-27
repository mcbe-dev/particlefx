# ParticleFX integrations

## Standalone WebGL renderer

Run `python web/build.py` with the [build prerequisites](../README.md#author-and-verify). Copy `dist/particlefx.js` into your site. The MIT bundle includes the simulation and renderer. It works offline without gallery data. Pass a compiled Bedrock particle object and its texture to the following helper.

```html
<canvas id="fx" width="512" height="512"></canvas>
<script src="particlefx.js"></script>
<script>
async function preview(particle, pngBase64, children = []) {
  const clip = await ParticleFX.open(document.getElementById("fx"), {
    particle, texture: pngBase64, children,
    preview: {width: 4, height: 4, floor: 0.4, front: 0, variables: {yaw: 0}}
  }, {seed: 42, transparent: true});
  let start;
  function animate(now) {
    start ??= now;
    clip.draw(((now - start) / 1000) % 3, "diagonal");
    requestAnimationFrame(animate);
  }
  requestAnimationFrame(animate);
}
</script>
```

Each child is another `{particle, texture}` pair in a flat array. Supply all referenced event children with distinct identifiers. The texture accepts base64 or a PNG data URL. No texture paths or URLs are fetched. Each clip starts one cast. `draw(seconds, view)` returns the sampled time and sprite count. Seeking backwards replays the initial seed. Choose `front`, `diagonal`, `top` or `first`. Call `ParticleFX.normalize(input)` to check the structure and references without creating a canvas.

The external input profile accepts up to eight children, 262,144 JSON characters per effect, static textures up to 2048 × 4096 and one megapixel each, a four megapixel atlas and numeric preview variables. Sampling stops at ten seconds. A shared budget limits each external timeline to 16,384 emission attempts and child starts. The renderer implements a subset of Bedrock features. Static checks do not establish in-game compatibility or verify all Molang branches.

## Local MCP server

From the checkout, install the optional dependencies. The server uses standard input and output.

```sh
python -m pip install "Pillow>=9.1" "jsonschema>=4.18" "mcp>=2.3,<3"
npm ci --prefix web --ignore-scripts
node web/node_modules/playwright-core/cli.js install chromium
python -X utf8 skills/minecraft-particle/tools/fx.py mcp
```

Set the MCP client command to your Python executable and pass `-X`, `utf8`, the absolute path to `skills/minecraft-particle/tools/fx.py` and `mcp` as separate arguments. Restart after a catalog change to refresh the in-memory search index. Only run from a trusted checkout. The library contains executable Python recipes. The server accepts approved IDs or inline data and does not accept paths to Python modules, input files or output folders.

| Tool | Example arguments | Result |
| --- | --- | --- |
| particle_search | `{"query":"similar:gale_cut by:motion","limit":5}` | Ranked IDs, terms and summaries |
| particle_inspect | `{"name":"gale_cut"}` | Catalog record, evidence and matching guidance |
| particle_validate | `{"source":"verdant_reap"}` | Layer IDs and static preview warnings |
| particle_render | `{"source":"healing_field","times":[0.2,0.5]}` | PNG contact sheet |
| particle_compare | `{"sources":["gale_cut","claw_rend"],"view":"top"}` | PNG with 2–4 aligned rows |
| particle_analyze | `{"sources":["gale_cut"],"seed":42}` | Sampled frame metrics and bounds |
| particle_export | `{"namespace":"demo","scene":{"format":"particlefx.scene/1","layers":[{"id":"gale_cut"}]}}` | Fresh .mcpack path under out/mcp |

Each source may instead use the inline SDK object, up to 8 MiB per source. Capture accepts one to eight strictly increasing timestamps. Only approved library IDs can enter the CC0 export. External inputs keep their original ownership. Captures use a temporary directory and the server returns image bytes. No review queue is opened.

For direct Python use put `skills/minecraft-particle/tools` on the import path and call `particle_api.capture(["gale_cut"], [0.2, 0.4], "front")` to get the report and PNG bytes. Run `python -X utf8 skills/minecraft-particle/tools/test_particle_api.py` for a stdio round trip and `node --test web/sdk.browser.js` after the web build to test an offline embed.
