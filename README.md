# ParticleFX

**[Open the 3D playground](https://mcbe-dev.github.io/particlefx/)** · [For creators](#quick-start-for-creators) · [For AI agents](#quick-start-for-ai-agents) · [License](#license)

Explore **1,044 human-approved Minecraft Bedrock particle effects**. People select AI-generated effects for their value as references. Preview and customize them in a browser without launching Minecraft, or have an AI agent work from the same recipes.

[Textures and particle behavior are CC0](skills/minecraft-particle/library/LICENSE). Use them commercially without credit. The [site and renderer use MIT](LICENSE).

[![ParticleFX previews of a blue frost rune, a phoenix rising from sparks and a pink lotus closing around the player](web/share.png)](https://mcbe-dev.github.io/particlefx/)

**Try the featured effects** · [Frost Rune](https://mcbe-dev.github.io/particlefx/#frost-rune) · [Phoenix Rise](https://mcbe-dev.github.io/particlefx/#phoenix-rise) · [Lotus Refuge](https://mcbe-dev.github.io/particlefx/#lotus-refuge)

## Quick start for creators

Add a sword sweep to your world using only a browser and Minecraft Bedrock.

1. Open [Gale Cut in three views](https://mcbe-dev.github.io/particlefx/#gale-cut?mode=three). Adjust **Motion** and **Colors**. Switch to **4-view** to check what the wielder sees.
2. Choose **Files → Compose this effect** to keep your edits. Set **Namespace** to `demo` and choose **Export .mcpack**.
3. Open the downloaded pack in Minecraft, activate it in a world with commands enabled and run the command below.

```mcfunction
/particle demo:gale_cut ~ ~ ~
```

[![Gale Cut sweeping across the player from the front, diagonally and overhead](docs/gale-cut.gif)](https://mcbe-dev.github.io/particlefx/#gale-cut?mode=three)

Gale Cut starts at the wielder’s feet and defaults to yaw 0°. To turn the sweep with the wielder, pass `variable.yaw` in degrees from your script. The [recipe](skills/minecraft-particle/library/gale_cut.py) draws both sides of the blade so the sweep stays visible from behind.

## Quick start for AI agents

Choose **Info → Copy for AI** on an effect to share its catalog record, recipe link and preview URL. Give an agent with repository access the [particle skill](skills/minecraft-particle/SKILL.md) and a brief like this one.

> Read `skills/minecraft-particle/SKILL.md`. Compare `gale_cut` and `claw_rend` at 0.15, 0.25, 0.35 and 0.45 seconds. Make a short ice slash with Gale Cut’s thin leading edge and three fading shards. Check the first-person and diagonal views with the same seed. Show me a private HTML review and list what still needs a Bedrock test. Keep the draft private until I approve it.

To look up the same reference locally, use Python 3.10+ in a trusted checkout. Loading a Python recipe executes its code.

```sh
git clone https://github.com/mcbe-dev/particlefx.git
cd particlefx
python -m pip install "Pillow>=9.1" "jsonschema>=4.18"
python skills/minecraft-particle/tools/fx.py search "shape:slash element:wind" --limit 3 --json
python skills/minecraft-particle/tools/fx.py inspect gale_cut --json
```

The [same search in the playground](https://mcbe-dev.github.io/particlefx/?q=shape%3Aslash%20element%3Awind) returns Gale Cut. Inspect `technical.inputs`, `technical.script` and `technical.dependencies` to see what the caller must supply.

[Render the comparison](#capture-a-webgl-preview) · [More prompts](skills/minecraft-particle/docs/authoring.md#prompts-to-copy) · [Connect an MCP client](docs/integrations.md#local-mcp-server) · [Browse the recipes](skills/minecraft-particle/library/)

## Find an effect

| Goal | Try in the playground | What to look for |
| --- | --- | --- |
| Mark a healing area | [`green healing ground area`](https://mcbe-dev.github.io/particlefx/?q=green%20healing%20ground%20area) | [Healing Field](https://mcbe-dev.github.io/particlefx/#healing-field) leaves the central cross visible as sprouts rise. |
| Reuse a movement | [`similar:gale_cut by:motion`](https://mcbe-dev.github.io/particlefx/?similar=gale_cut&by=motion) | Change **Compare by** to see how the closest matches change. |
| Find a trail without fire | [`style:trail -element:fire`](https://mcbe-dev.github.io/particlefx/?q=style%3Atrail%20-element%3Afire) | The minus sign excludes effects tagged with fire. |
| Connect two moving targets | [`script api`](https://mcbe-dev.github.io/particlefx/?q=script%20api) | Try **View → Model → 2 points** on [Twin Shackle](https://mcbe-dev.github.io/particlefx/#twin-shackle). |
| Check in-game evidence | [`tested:partial`](https://mcbe-dev.github.io/particlefx/?q=tested%3Apartial) | Open **Info** on [Frost Shatter](https://mcbe-dev.github.io/particlefx/#frost-shatter) for a Bedrock and WebGL frame pair. |

The English interface accepts [English and Korean searches](skills/minecraft-particle/docs/search.md). Copy the URL to share results such as [newest trails](https://mcbe-dev.github.io/particlefx/?category=trail&sort=newest).

## Preview and share

| Task | Controls |
| --- | --- |
| Check an angle | Drag in **Free**, start **Orbit** or use **3-view** for front, diagonal and overhead views. **4-view** adds a first-person approximation without hands or a weapon. |
| Share a variation | Adjust **Motion**, **Colors** or **View**, then copy the URL. Try [a recolored Falcon Dive](https://mcbe-dev.github.io/particlefx/#falcon-dive?size=1.3&amount=1.65&life=0.85&speed=0.85&spread=0.7&hue=-135). |
| Save an image | **Files → Preview** records the current layout as a PNG or GIF. **Texture** downloads the sprite sheet used by Bedrock. |
| Reuse an effect with children | For [Verdant Reap](https://mcbe-dev.github.io/particlefx/#verdant-reap), use **Files → All effects → ZIP**. Extract both directories into your resource pack and trigger only the parent. |
| Study the construction | Open **Info** for the recipe, related effects and available tuning notes. The [illustrated guide](skills/minecraft-particle/docs/techniques.md) explains six techniques. |

<details>
<summary>Filters, cameras and download behavior</summary>

- In **Filters**, several choices within a group match any of them. Different groups apply together. Each particle appears once under its primary style in **All** and can belong to multiple filters. **Newest** follows the first Git addition and requires repository history.
- Back and Forward restore the query, filters, category, comparison mode for similar effects and sort order. Selecting an effect keeps those choices in its link.
- Press **3-view** again to change the layout. Pause freezes both the camera and the effect. Dragging in Orbit returns to Free. First-person view looks along +Z from 1.68 blocks above the player’s feet. Linked previews aim toward the target. See [target controls and script examples](docs/targeting.md).
- Right-click or long-press the preview for file actions, or focus it and press **Shift+F10**. A GIF starts at the current frame. Orbit records a full turn. Individual JSON and texture downloads contain only the parent.
- The hosted site runs [compression tools](web/codecs.txt) in your browser. It keeps smaller exports only if decoded pixels, GIF timing and loop count match. If optimization fails, you get the original. Library ZIPs include the particle license notice.

</details>

### Compare effects

Select two to four effects with **Compare**. Your selection survives a new search. Scrub the shared timeline or inspect the sprite sheets under **Textures**. Each effect keeps its own repeat interval, so a short cast may repeat during a longer one.

### Compose a scene

[Open the ice trap scene](https://mcbe-dev.github.io/particlefx/#scene=%7B%22format%22%3A%22particlefx.scene%2F1%22%2C%22layers%22%3A%5B%7B%22id%22%3A%22frost_rune%22%2C%22z%22%3A-3.31%7D%2C%7B%22id%22%3A%22frost_shatter%22%2C%22start%22%3A1.15%7D%5D%7D) and scrub past **1.15 seconds**. Frost Rune marks the ground, then Frost Shatter bursts over it. The rune normally appears 3.31 blocks ahead, so the first layer moves it back to the scene origin.

[View the scene JSON](docs/ice-trap.json) · [Build its resource pack](#export-a-bedrock-resource-pack)

Use **Compare → Compose** to layer up to four effects. Set offsets in blocks and times in seconds. Zero repeat means a single cast. Share layers and settings with **Copy scene link** or **Save JSON**. Reopen a file with **Load JSON**.

<details>
<summary>Scene JSON and playback limits</summary>

```json
{
  "format": "particlefx.scene/1",
  "layers": [
    { "id": "frost_rune", "z": -3.31 },
    { "id": "frost_shatter", "start": 1.15 }
  ]
}
```

Each layer refers to a library ID. **Add layer** uses the latest edits for that effect. Save a scene to see all fields, including motion, color and target settings. Layer order affects blending. Collisions use the original preview floor. Linked effects use demo targets. Camera and playback controls stay local.

</details>

### Edit local Bedrock files

Choose **Import** and drop a ZIP, `.mcpack` or particle JSON files with their PNG textures. Edit the JSON and scrub the original and edited versions with the same seed. **Save assets ZIP** exports the selected effect, its local event children and their textures. Save before switching effects or closing the editor.

The editor keeps inputs in memory, runs no pack scripts and adds nothing to the gallery. Imported assets retain their original licenses. Use standard JSON and stored or deflated ZIP entries. The limits are 4 MiB per file and 48 MiB each for selected files and extracted assets. [Preview limits](docs/integrations.md#standalone-webgl-renderer) also apply.

## Work with the CLI

Run the following commands from the repository root after the [Python setup](#quick-start-for-ai-agents).

### Capture a WebGL preview

Install Node.js 22+ and the Chromium version used by Playwright. The preview runs locally without a game or web server.

```sh
npm ci --prefix web --ignore-scripts
node web/node_modules/playwright-core/cli.js install chromium
python skills/minecraft-particle/tools/fx.py preview gale_cut --views front,diagonal,top,first --frames 8 --seed 42
python skills/minecraft-particle/tools/fx.py compare gale_cut claw_rend --at 0.15,0.25,0.35,0.45 --seed 42 --out out/blades
```

Open `out/preview/gale_cut/1-sheet.png` for the individual effect or `out/blades/compare-diagonal.png` for the comparison below. At 0.35 seconds, Gale Cut forms a continuous arc while Claw Rend still has three distinct strokes. [See the same frames in first person](docs/blades-first.png).

![Gale Cut and Claw Rend at 0.15, 0.25, 0.35 and 0.45 seconds, viewed diagonally](docs/blades-diagonal.png)

### Check what the cameras see

```sh
python skills/minecraft-particle/tools/fx.py audit gale_cut --check-yaw --frames 12 --fps 60 --slow-fps 15
```

Read `quality` in `out/audit/gale_cut/manifest.json`. For example, `edge` at 0.25 seconds flags a sweep crossing the first-person frame boundary. A `blank_uv` warning flags a fully transparent sprite region. Inspect the corresponding frames before changing the effect. Add `--repair` to test a corrected JSON copy for [supported fixes](skills/minecraft-particle/docs/authoring.md#interpret-audit-results). The source stays untouched.

<details>
<summary>Capture options and how to read the measurements</summary>

- Use `--json` for machine-readable output. The manifest records requested and simulated times, sprite counts, particle center ranges in blocks and visible pixel bounds for each view. Bounds start at the upper left. A null box means no visible change.
- Use `--model player` to show the body or `--model two --span 4 --path still` for a fixed link. `--transparent` hides the floor, body and markers. Check additive glow against an opaque background too.
- Replace a comparison ID with a trusted draft path to compare versions. Each `compare-<view>.png` uses one row per recipe. The manifest measures differences from the first row.
- The audit checks normal and slow playback with and without the model. It reports timing, coverage, occlusion, sprite counts and similarities to approved work. `--check-yaw` compares particle centers at 0° and 90° with a 0.03-block tolerance. Check orientation separately. Invalid recipes, non-finite data and sampled UVs outside the atlas cause a nonzero exit.

</details>

### Export a Bedrock resource pack

After [installing the web dependencies](#capture-a-webgl-preview), export a single effect or the [ice trap scene](#compose-a-scene).

```sh
python skills/minecraft-particle/tools/fx.py pack gale_cut --namespace demo --out out/demo.mcpack
python skills/minecraft-particle/tools/fx.py pack --scene docs/ice-trap.json --namespace demo --out out/ice.mcpack
```

Activate the pack to use the individual effects. To play the ice trap on a timer, extract the archive and call `cast(dimension, origin)` from `examples/scene.js` in a behavior pack. See the included `README.txt` for commands and [targeting examples](docs/targeting.md#integration) for effects that need live entities.

### Use in Bedrock

Already have a resource pack? Python and Pillow can write the compiled JSON, textures, event dependencies and `ParticleFX-CC0.txt` directly into it. Replace `out/resource_pack` with your pack directory.

```sh
python skills/minecraft-particle/tools/fx.py export gale_cut verdant_reap --out out/resource_pack
```

This preserves the library namespace, so the command is `/particle mcfx:gale_cut ~ ~ ~`. Update the JSON and PNG together. Use the exporter to compile billboard expressions before installing a recipe. Your game code handles targeting, damage and other gameplay.

## Reference catalog

AI writes the bilingual [metadata](skills/minecraft-particle/docs/metadata.md), which people can [review separately](skills/minecraft-particle/docs/metadata.md#review-the-classification). The catalog excludes pending drafts and lists child effects under their parents.

- [Catalog JSON](https://mcbe-dev.github.io/particlefx/catalog.json) and [taxonomy JSON](https://mcbe-dev.github.io/particlefx/taxonomy.json) supply the records and search vocabulary. To query a local build, append `--catalog dist` to a search or inspection command.
- Gale Cut uses `gale_cut` in the CLI and scenes, `mcfx:gale_cut` in the original pack and `#gale-cut` in a [playground link](https://mcbe-dev.github.io/particlefx/#gale-cut).
- **Bedrock checks cover part of the library.** See **Info** for each effect’s test status and the [Bedrock lab](docs/bedrock-lab.md) for camera setup, measurements and regression checks.

### Integrate the renderer

Embed [`particlefx.js`](https://mcbe-dev.github.io/particlefx/particlefx.js) in another site with the [standalone WebGL example](docs/integrations.md#standalone-webgl-renderer). The bundle works offline with your own Bedrock JSON and PNG. The [local MCP server](docs/integrations.md#local-mcp-server) provides seven tools for search, inspection, validation, rendering, comparison, analysis and pack export.

## Author and verify

1. Start with the [particle skill](skills/minecraft-particle/SKILL.md), [reviewed examples](skills/minecraft-particle/docs/field-effects.md) and [pixel art and motion guide](skills/minecraft-particle/docs/style.md). Use original or CC0-compatible assets.
2. Pair `candidates/<name>.py` with `candidates/<name>.meta.json`. Set the recipe’s `TAGS` in order of importance. Validate both files with `python skills/minecraft-particle/tools/fx.py check candidates/<name>.py`.
3. Run `python web/build.py --drafts` and open `out/drafts.html`. Follow the [authoring workflow](skills/minecraft-particle/docs/authoring.md) and share a [private HTML review](skills/minecraft-particle/docs/live-review.md). Keep unapproved drafts, votes and backups out of commits.
4. After human approval, follow the [release steps](skills/minecraft-particle/docs/field-effects.md#publish-an-approved-selection). Pushes to `main` run the [Pages workflow](.github/workflows/playground.yml).

<details>
<summary>Review feedback and renderer limits</summary>

Use `python skills/minecraft-particle/tools/fx.py feedback slash --json` to retrieve curated guidance. Add `--local out/rounds/index.json --match slash` for counts from matching private revisions. Raw notes require `--show-notes`. Keep individual decisions private. See [review reasons](skills/minecraft-particle/docs/live-review.md#record-reasons-privately).

The WebGL preview handles creation, timeline and expiration events for local `mcfx:` emitter children. Set `INTERNAL = True` on the sibling child recipe to keep it off the shelf. Bound emitters, manual particle events, collisions that fire events, sounds and randomized event branches are outside this preview’s scope. The Python-only preview simplifies directed faces and skips events. See the in-game studies of [chains](docs/chain-rendering.md), [billboards](docs/bedrock-billboards.md) and [paired frame samples](docs/bedrock-samples.md).

</details>

<details>
<summary>Build the public site and run tests</summary>

After the [Python setup](#quick-start-for-ai-agents), run `python web/build.py` and open `dist/index.html` for a standalone build. For optimized downloads, install the [web dependencies](#capture-a-webgl-preview), build with codecs and serve the result over HTTP.

```sh
python web/build.py --with-codecs
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [the local playground](http://127.0.0.1:8000/). Run these checks from the repository root in a second terminal. The browser tests use Playwright Chromium.

```sh
python skills/minecraft-particle/tools/test_catalog.py
python skills/minecraft-particle/tools/test_feedback.py
python skills/minecraft-particle/tools/test_packs.py
python -X utf8 skills/minecraft-particle/tools/test_rounds.py
python -X utf8 skills/minecraft-particle/tools/test_preview.py
python web/search_parity.py
python web/parity.py
node --test web/renderer.test.js web/optimizer.test.js
python -X utf8 skills/minecraft-particle/tools/review.py --metadata
node --test --test-concurrency=1 web/navigation.browser.js web/search.browser.js web/review.browser.js web/compare.browser.js web/studio.browser.js web/sdk.browser.js web/editor.browser.js web/bedrock.browser.js
```

</details>

## License

| Material | Terms |
| --- | --- |
| [Particle recipes](skills/minecraft-particle/library/), generated textures, particle JSON, Molang, child events and particle-specific Script API drivers | [CC0 1.0 Universal](skills/minecraft-particle/library/LICENSE) · Use, modify and redistribute them, including commercially, without attribution. |
| Original website, renderer, authoring tools, annotations and documentation | [MIT](LICENSE) · Include the copyright and permission notice when redistributing the software. |
| Third-party materials and files you import | Their own terms apply. See the [sprite sources](skills/minecraft-particle/sprites/snowstorm/SOURCE.md) and [codec notices](web/codecs.txt). |

## Credits

- [pixelfx](https://github.com/patch-gg/pixelfx) inspired the draft, render, inspect and refine workflow.
- [Wintersky](https://github.com/JannisX11/wintersky) informed the preview’s particle behavior.
- [Snowstorm](https://github.com/JannisX11/snowstorm) by JannisX11 provided the unmodified ball, dirt, leaves and magic sprites under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- [Mojang’s Bedrock samples](https://github.com/Mojang/bedrock-samples) provided a reference for comparisons. No Mojang files are included.

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.
