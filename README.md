# particlefx

[Open the 3D playground](https://mcbe-dev.github.io/particlefx/) · [Browse the recipes](skills/minecraft-particle/library/) · [Make a particle](skills/minecraft-particle/SKILL.md)

The playground includes 979 approved Minecraft Bedrock particle effects. **[CC0 particles](skills/minecraft-particle/library/LICENSE)** are free to use, modify and redistribute in personal and commercial projects without attribution. Each Python recipe draws a pixel texture, defines the Bedrock particle JSON and describes how to preview the effect. Use the playground to tune and download individual effects, or export a set directly into a resource pack with Python.

[![Gale Cut sweeping across the player in front, diagonal and overhead views](docs/gale-cut.gif)](https://mcbe-dev.github.io/particlefx/#gale-cut?mode=three)

## Find an effect

Search by name, full ID, description or technique. Try `green healing ground area`, `mcfx:healing_field`, `similar:gale_cut` or `style:trail -element:fire`. Open **Filters** for counts and additional constraints. Select several options in a group to match any of them. Different groups apply together. See the [search guide](skills/minecraft-particle/docs/search.md) for CLI commands and query syntax.

Choose a visual style to narrow the list. Each effect appears once under its primary style in **All**. It also appears under each matching filter, so tag counts overlap.

Toggle **newest** to see recent additions first, including within a style or search. The order follows Git additions, so editing a recipe keeps its place. Use a full Git checkout for complete history. Builds without history hide this toggle.

The address bar tracks the query, filters, similar effect, category and sort order. Copy the URL to share a list such as [newest trails](https://mcbe-dev.github.io/particlefx/?category=trail&sort=newest). Back and Forward restore these selections. Opening a particle keeps them in its link.

| Look for | Tags | Examples |
|---|---|---|
| Hits and movement | `burst`, `trail` | [Heavy Landing](https://mcbe-dev.github.io/particlefx/#heavy-landing), [Ember Rush](https://mcbe-dev.github.io/particlefx/#ember-rush) |
| Formations and wraps | `structure`, `orbit` | [Chain Bind](https://mcbe-dev.github.io/particlefx/#chain-bind), [Storm Lock](https://mcbe-dev.github.io/particlefx/#storm-lock) |
| Atmosphere | `cloud`, `drift` | [Shade Shift](https://mcbe-dev.github.io/particlefx/#shade-shift), [Petals](https://mcbe-dev.github.io/particlefx/#petals) |
| Spell effects | `magic`, `glow` | [Frost Shatter](https://mcbe-dev.github.io/particlefx/#frost-shatter), [Crystal Relay Cube](https://mcbe-dev.github.io/particlefx/#crystal-relay-cube) |
| Recognizable subjects | `icon`, `creature` | [Quest Ping](https://mcbe-dev.github.io/particlefx/#quest-ping), [Night Flock](https://mcbe-dev.github.io/particlefx/#night-flock) |

## Preview and share

- Adjust **Motion** and **Colors**. Under **View**, change the backdrop, playback speed, zoom and reference model. Choose **none**, **player**, **1 point** or **2 points**. Copy the URL to share a preset. Changes update the current history entry.
- Drag in **Free** or start **Orbit**. Dragging during Orbit switches to Free. Pause freezes the effect and camera together.
- Choose **3-view** for synchronized front, diagonal and overhead cameras. Press it again to switch between a row and a wide view above two smaller views. Resizing preserves your choice.
- Open **Info** for techniques, clickable tags, related effects, recipe links and **Copy for AI**. Search the shelf for a technique name or `script api`. See [targeted particle previews](docs/targeting.md) for the controls and integration examples.
- Choose **4-view** for a synchronized 2×2 grid. The top left looks forward along +Z from 1.68 blocks above the player’s feet. It hides the body. Linked point previews aim from behind the source toward the target. The other panels show the front, diagonal and overhead views. This is a camera approximation without hands or a weapon model.
- Open **Files** or right-click or long-press the preview. Keyboard users can focus the canvas and press **Shift+F10**. Copy the identifier, command or JSON, or download the JSON and texture.
- For linked effects, use **All effects → ZIP** and extract both directories into your resource pack. Trigger the parent once. Individual JSON and texture buttons save only the parent.
- On the hosted site, preview PNGs, texture PNGs and GIFs are optimized locally on download. The browser loads [OxiPNG or Gifsicle and omggif](web/codecs.txt) on demand. The GIF encoder keeps its existing palette and timing. The worker accepts a smaller file only after checking decoded pixels, including every GIF frame boundary, total duration and loop count. A busy worker, timeout, blocked module or failed check leaves the original export intact. ZIP downloads use the original textures and include the particle license notice.
- **Files → Preview** saves the current view as a PNG or starts a GIF at the current frame. Orbit records a full turn. Both formats preserve the selected multi-view layout. Use **Texture** for the sprite sheet that goes into the pack.

## Learn from a recipe

The [illustrated technique guide](skills/minecraft-particle/docs/techniques.md) covers two-sided sweeps, ground marks, travelling waves, rotating solids, targeted links and child events. Open **Info** on an example for its source excerpt and tuning notes. Use `python skills/minecraft-particle/tools/fx.py techniques` to list examples or `python skills/minecraft-particle/tools/fx.py techniques gale_cut --json` for one guide.

## Compare effects

Choose **Compare** (the split-panel icon on mobile), then select two to four effects. Selections persist across searches. Open the comparison, scrub the timeline or replay it at a slower speed. Camera and playback controls apply to all panels. **Textures** shows the original strips and any child textures. Close the comparison to change the selection. Cancel returns to individual previews.

For a local comparison use `python skills/minecraft-particle/tools/fx.py compare gale_cut claw_rend --at 0.15,0.25,0.35,0.45 --out out/blades` after the setup below. Replace the second name with a draft path to compare two versions, even if the filenames match. Each `compare-<view>.png` uses one row per recipe. The manifest reports differences from the first recipe in repeat interval, sampled sprite count, visible pixels and center span.

Both interfaces use seconds from the same start, independent seeded simulations, and a shared exterior scale. They preserve each subject's focus and repeat interval. Shorter effects may repeat during the longest cycle. First-person views always use the eye camera.

## Compose a scene

Open **Compare**, select one to four effects, then **Compose**. Edit the start time in seconds, X/Y/Z offset in blocks, sprite size, lifetime multiplier and optional tint. Scrub or play from the shared clock. Linked effects use their demo targets. The layer order controls blending. Particle collisions still use each original preview floor.

In a particle's **Files** tab choose **Compose this effect** to carry its adjustments into a scene. **Add layer** uses the latest edits for that effect. **Copy scene link** shares a self-contained URL fragment with the current layers. Repeat is in seconds, with zero for a single cast. Camera and playback controls remain local. A pack uses the requested namespace and the library ID of each layer.

**Save JSON** and **Load JSON** share a recipe with another person or an AI. A minimal file is `{"format":"particlefx.scene/1","layers":[{"id":"healing_field"},{"id":"gale_cut","start":0.4,"y":1,"size":0.7,"life":1.2,"tint":"#aceeff"}]}`. The optional layer fields include amount, speed, spread, lift, every, hue, saturation, light, span, model, path, pointSpeed and colors (up to twelve original hex keys mapped to replacement colors). Files reference the current library. Linked effects may repeat during a long scene.

## Export a Bedrock resource pack

In **Compose**, set a lowercase namespace and choose **Export .mcpack**. From the repository root with Node 22+ and Python, install the PNG encoder with `npm ci --prefix web --ignore-scripts` for color adjustments, then run one of these commands.

```sh
python skills/minecraft-particle/tools/fx.py pack gale_cut verdant_reap --namespace demo --out out/demo.mcpack
python skills/minecraft-particle/tools/fx.py pack --scene particle-scene.json --namespace demo --out out/scene.mcpack
```

Import the file and activate the resource pack. Each export receives new pack UUIDs. Remove older packs that use the same identifiers. Extract the archive to read README.txt, inspect the CC0 notice and use the example drivers in your own behavior pack. Only the resources are activated on import. The timed example handles ordinary layers and numeric variables. Provide numeric overrides for expression inputs. Mixed scenes requiring live targets include individual drivers to call from your own script.

## Capture a WebGL preview

Run these commands from the full repository with Python 3.10+, Pillow and Node.js 20+. Chromium only needs to be installed once per Playwright version.

~~~sh
npm ci --prefix web --ignore-scripts
node web/node_modules/playwright-core/cli.js install chromium
python skills/minecraft-particle/tools/fx.py preview gale_cut --views front,diagonal,top,first --frames 8 --seed 42
python skills/minecraft-particle/tools/fx.py preview twin_shackle --at 0.2,0.75,1.3 --transparent --out out/shackle
~~~

Open `1-sheet.png` in `out/preview/gale_cut/`. Each row uses a playground camera. The tool also saves individual PNGs, the source textures including event children, and `manifest.json`. Pass `--json` for machine-readable stdout. Supply a trusted recipe path to inspect a draft without publishing it. Use separate output directories to keep earlier runs.

The capture uses local scripts and headless Chromium. Set `--model player` to include the reference body. Transparent captures remove the floor, body and markers while keeping the same motion. Additive glow depends on the backdrop. Use an opaque capture to check its appearance. Use `--model two --span 4 --path still` for a fixed two-point cast.

Samples use the center of each interval within one repeat or the specified `--seconds` window. The manifest distinguishes requested time from the simulated time in seconds. The renderer advances at `--fps` and keeps its internal fixed steps where required. Bounds are particle center ranges in blocks. Each view reports changed pixels against a frame without particles and an inclusive pixel box from the upper left. Empty views have a null box. Results are browser observations. Check gameplay and exact Bedrock behavior separately.

The [private review](skills/minecraft-particle/docs/live-review.md#record-reasons-privately) supports optional reasons and notes for each vote. Use `python skills/minecraft-particle/tools/fx.py feedback slash --local out/rounds/index.json --match slash --json` to retrieve curated guidance and revision-matched local counts. Raw notes require an explicit `--show-notes`. Keep results and backups private.

## Check what the cameras see

~~~sh
python skills/minecraft-particle/tools/fx.py audit gale_cut --check-yaw --frames 12 --fps 60 --slow-fps 15
~~~

The audit runs the existing recipe checks and compares WebGL samples with and without the model. Inspect `out/audit/gale_cut/manifest.json`, the labeled sheet, and individual frames in `slow/`. Both passes request the same times. Actual simulation times can differ. The viewer keeps fixed simulation steps for some effects even at low frame rates.

Recipe failures, non-finite data and sampled UVs outside the atlas produce a nonzero exit code. Warnings identify brief or missing appearances, model occlusion, edges, sudden changes in the visible center and lower visibility at slow frame rates. Inspect the reported views and timestamps. A fast sweep may intentionally cross a camera edge. Use `--check-yaw` for directional casts whose centers should turn with the emitter. It compares positions at 0° and 90° with a 0.03 block tolerance. Inspect orientation and fixed world details separately.

The audit also reports peak coverage per camera, first-person center obstruction, blank sprites, timing gaps, sprite counts and possible matches in the approved library. For a trusted recipe, add `--repair` to test a corrected JSON copy. See the [authoring guide](skills/minecraft-particle/docs/authoring.md) for thresholds and scope.

## Use in Bedrock

For batch export, install Python 3.10+ and Pillow 9.1+.

```sh
git clone https://github.com/mcbe-dev/particlefx
cd particlefx
python -m pip install "Pillow>=9.1"
python skills/minecraft-particle/tools/fx.py list --tag trail
python skills/minecraft-particle/tools/fx.py export gale_cut heavy_landing --out path/to/resource_pack
```

Export writes `particles/<name>.json` and `textures/particle/mcfx/<name>.png` into an existing resource pack. For library exports it also adds `ParticleFX-CC0.txt` at the pack root. This notice covers only the ParticleFX assets. Activate the pack in your world and trigger the effect at the intended origin.

```mcfunction
/particle mcfx:gale_cut ~ ~ ~
```

Gale Cut starts at the wielder's feet and defaults to yaw 0. To follow a particular facing, supply `variable.yaw` in degrees from the caller. Check each recipe for its origin and inputs. Effects such as `crit`, `soul` and `spell` use host variables for direction or color. The particle files provide visuals. The caller handles targeting, damage and other gameplay.

## Reference catalog

The public build writes `dist/catalog.json` and `dist/taxonomy.json` alongside the standalone page. Both the page and the CLI use the same approved library. Candidate recipes stay private. The [metadata guide](skills/minecraft-particle/docs/metadata.md) covers the bilingual descriptions and classifications for every visible effect. People approved the effects. AI drafted the annotations, which can be [reviewed separately](skills/minecraft-particle/docs/metadata.md#review-the-classification). The English interface accepts English and Korean search terms.

## Edit local Bedrock files

Open **Import** and drop a ZIP, .mcpack or a set of particle JSON and matching PNG files. Choose a particle and edit its JSON while scrubbing the original and edited clips at the same seed. The editor reads standard JSON, stored or deflated ZIP entries and local event children. It does not execute scripts. Preview warnings describe renderer limits. **Save assets ZIP** contains the selected definition, required event children and textures. It excludes unrelated pack contents and adds no license. Save before switching particles or closing the editor.

Inputs stay in memory. There is a 48 MiB limit on selected files and total extracted assets, with 4 MiB per file and the [SDK preview limits](docs/integrations.md). The editor does not add these files to the public gallery.

## Integrate the renderer

The public build also produces `dist/particlefx.js`, a standalone WebGL renderer with no gallery data. See [SDK and local MCP tools](docs/integrations.md) for an offline embed, raw Bedrock JSON and PNG inputs, the seven stdio tools, input limits and integration tests.

## Author and verify

The web preview supports creation, timeline and expiration events on emitters and particles for local `mcfx:` children of type `emitter`. Use a sibling recipe named after the child identifier and set `INTERNAL = True` to hide it from the shelf. The CLI export includes dependencies. The offline Python preview does not run events. Bound emitters, manual particle events, collision events, sounds and randomized event branches are outside this preview's scope.

Use the [authoring workflow and copyable prompts](skills/minecraft-particle/docs/authoring.md) to create, revise or inspect an effect with the shared renderer. Start with [the particle skill](skills/minecraft-particle/SKILL.md), [18 reviewed field effects](skills/minecraft-particle/docs/field-effects.md) and [pixel art and motion guidelines](skills/minecraft-particle/docs/style.md). The skill folder includes the library, tools and references. For Claude Code, copy `skills/minecraft-particle` into `~/.claude/skills/`. Keep the repository available for the web renderer and [standalone review pages](skills/minecraft-particle/docs/live-review.md).

Install `jsonschema>=4.18` for validation and catalog builds. Use original or CC0-compatible material for all particle assets.

1. Put a recipe in `candidates/<name>.py`. Add an ordered `TAGS` list. The existing catalog uses [styles.json](skills/minecraft-particle/tools/styles.json). Run `python web/build.py --drafts` and open `out/drafts.html` to preview candidates. Only this private build lets a local draft override a library entry.
2. Add `candidates/<name>.meta.json` following the [metadata guide](skills/minecraft-particle/docs/metadata.md). Run `python skills/minecraft-particle/tools/fx.py check candidates/<name>.py`. Use `--recipe-only` for an early draft. Use `render` with the same path for offline sprite and timing checks.
3. Build the playground and open `dist/index.html`. Review the first play and repeats from multiple angles. Use Node.js for the tests below.

```sh
python -m pip install "jsonschema>=4.18"
python skills/minecraft-particle/tools/test_catalog.py
python skills/minecraft-particle/tools/test_feedback.py
python skills/minecraft-particle/tools/test_packs.py
python -X utf8 skills/minecraft-particle/tools/test_rounds.py
npm ci --prefix web --ignore-scripts
python web/build.py --with-codecs
python web/search_parity.py
node --test web/renderer.test.js web/optimizer.test.js
python web/parity.py
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Visit http://127.0.0.1:8000/ to test the worker. For the original standalone HTML build without npm dependencies, run `python web/build.py`. Opening the file directly uses unoptimized downloads.

To test list history and shared links in Chromium after building, run the optional browser test from the repository root.

```sh
npm ci --prefix web --ignore-scripts
node web/node_modules/playwright-core/cli.js install chromium
python -X utf8 skills/minecraft-particle/tools/review.py --metadata
node --test web/navigation.browser.js web/search.browser.js web/review.browser.js web/compare.browser.js web/studio.browser.js web/sdk.browser.js web/editor.browser.js web/bedrock.browser.js
python -X utf8 skills/minecraft-particle/tools/test_preview.py
```

Use the CLI or playground export for the final files. The recipe loader compiles billboard expressions for Bedrock. When updating an installed effect, replace both the JSON and the texture together.

The tests cover renderer behavior and compare authored Python recipes with the compiled JSON running in JavaScript. The offline renderer simplifies directed faces. [Chain tests on Bedrock for Windows](docs/chain-rendering.md) document the in-game checks and their limits. The [billboard study](docs/bedrock-billboards.md) covers the 138-recipe audit and 15 in-game effects. The [paired frame study](docs/bedrock-samples.md) adds 32 sampled effects. See the [Bedrock lab](docs/bedrock-lab.md) for automated capture, the expanded sample and offline regression checks. The full catalog has not been verified in game.

After approval, `python skills/minecraft-particle/tools/fx.py accept candidates/<name>.py` copies the checked recipe to `library/` and its companion to `metadata/<name>.json`. Verify both before removing the drafts. Pushes to `main` run the [Pages workflow](.github/workflows/playground.yml) to test, build and publish the playground.

## Credits

- [pixelfx](https://github.com/patch-gg/pixelfx) for the draft, render, look, refine method.
- [Wintersky](https://github.com/JannisX11/wintersky) for the particle behavior the preview follows.
- [Snowstorm](https://github.com/JannisX11/snowstorm) by JannisX11 for the ball, dirt, leaves and magic sprites, released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The files are unmodified and their motion is made here. [SOURCE.md](skills/minecraft-particle/sprites/snowstorm/SOURCE.md) has the exact files and the license statement.
- [Mojang/bedrock-samples](https://github.com/Mojang/bedrock-samples) as the measuring stick. No Mojang files are included here.

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.

## License

- **[CC0 1.0 Universal](skills/minecraft-particle/library/LICENSE)** covers the particle recipes, generated textures, Bedrock JSON, Molang, child events and the particle logic in exported Script API drivers. See the [legal code](https://creativecommons.org/publicdomain/zero/1.0/legalcode).
- **[MIT](LICENSE)** covers the rest of the original project, including the website, renderer, tools, annotations and documentation.
- Third-party materials keep their original terms. See [Snowstorm sprite credits](skills/minecraft-particle/sprites/snowstorm/SOURCE.md) and the [codec notices](web/codecs.txt).
