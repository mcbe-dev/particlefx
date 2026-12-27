# Reference catalog v1

The public catalog contains one record per visible library recipe. The same build produces a standalone playground and two UTF-8 files, `catalog.json` and `taxonomy.json`. Both work offline. All 1,003 visible effects have English and Korean annotations. The public UI uses English. Search and the CLI can use both languages. The particle approval and historical game evidence are independent of the AI-written annotations.

## Build and verify

Run from the repository root with Python 3.10+ and Node.js for the renderer comparison.

```sh
python -m pip install "Pillow>=9.1" "jsonschema>=4.18"
python skills/minecraft-particle/tools/fx.py catalog check
python skills/minecraft-particle/tools/fx.py catalog build --out out/index
python skills/minecraft-particle/tools/test_catalog.py
python web/build.py
```

The final command writes the same index files to `dist/` and embeds the annotations in the standalone HTML. A checkout without Git history yields null addition ranks. A full checkout orders additions by the first appearance of the library file. Editing a recipe keeps its place.

Only `library/*.py` supplies public entries. Internal event children remain available to their parents. The build rejects orphan metadata, so keep pending annotations outside `metadata/`. Run `python web/build.py --drafts` to include candidates in `out/drafts.html`. A same-name candidate overrides the local preview only. Explicit batch selections in the [review tool](live-review.md) never generate public JSON.

## Annotate a recipe

Write `candidates/<name>.meta.json` beside `candidates/<name>.py`. For rolling reviews use the same pair in the round directory. During development `fx.py check --recipe-only` allows an unfinished draft. Before review run `python skills/minecraft-particle/tools/fx.py check candidates/<name>.py`. Validation checks the identifier, ordered styles, required fields, translations and taxonomy IDs. Only internal event children omit the companion.

After approval `fx.py accept` installs the recipe and `metadata/<name>.json` together. Publish both. For a correction to an existing classification, edit its JSON in `metadata/` and run the build and checks above. Neither public build nor catalog check accepts missing or orphan annotations.

Start with [Healing Field](../metadata/healing_field.json) and the [metadata schema](../schemas/metadata.schema.json). Match the filename to the Python stem. Record the visible result in both languages. Use the learning field to name one technique another author can reuse. Put subject-specific nouns in keywords and shared synonyms in the [taxonomy](../taxonomy/). Check both time and angle before assigning shape and motion.

| Field | Source and meaning |
| --- | --- |
| `id`, `identifier`, `summary` | Filename stem, compiled Bedrock identifier and original one-line recipe summary |
| `style` | Ordered TAGS or the existing styles.json fallback. The first style determines the shelf. |
| `metadata.purpose` | Intended use. A green projectile alone does not imply healing. |
| `metadata.shape`, `motion` | Dominant silhouette and how it changes. A narrow stationary rift uses line, a sweeping cut uses slash. |
| `metadata.element`, `color` | Material and perceived palette after tinting. Use an empty array for an ambiguous material. |
| `metadata.placement`, `origin` | Where the effect appears and, optionally, where to spawn it. A high icon may be emitted at the feet. |
| `technical` | Compiled parent features, targeting driver, script requirement, facing, rate and shape components, texture dimensions, declared flipbook max_frame and transitive local event targets |
| `technical.inputs` | Preview variables plus detected yaw. Script-managed variables may have additional inputs. |
| `technical.offline_warnings` | Python preview limitations. The browser supports more cases. |
| `review` | Library approval, optional vanilla comparison ID and historical Bedrock evidence. Approval applies to the particle. Annotations are AI-authored. |
| `particle_license` | `CC0-1.0` applies to the recipe and its particle outputs. Catalog annotations use the project MIT license. |

The catalog excludes compiled particle payloads and image data. The [catalog schema](../schemas/catalog.schema.json) refers to the adjacent metadata schema. Version 1 uses three script values. `none` has no targeting driver, `optional` permits a regular cast, and `required` needs the driver for the intended behavior. Catalog tiling groups the web renderer's pixel and adaptive variants. The tests compare the driver requirement and common feature names against Rig for every visible effect.

[Observations](../observations.json) record historical samples as partial, with a version and report path. They do not establish that the latest recipe passed every view. Missing evidence is unknown.

## Review the classification

Run `python -X utf8 skills/minecraft-particle/tools/review.py --metadata` and open `out/metadata-v1.html` offline. This review uses approved sources even when a local draft has the same name. Search by identifier, label or keyword. Check the preview against both descriptions, the visible colors, the motion and the learning tip. Mark errors with a correction note. Export the results as JSON. The `annotations` object maps identifiers to revision-specific feedback. Keep it private and separate from recipe decisions. Never submit it to the rolling queue.

The original sample contains 50 effects. For the other 929, the migration used the recipes and six web preview samples per effect. Visible pixels supported palette selection. Low-contrast edges, brief transitions and camera-dependent silhouettes still need human judgment. Sampling does not establish Bedrock compatibility.

## Pilot evaluation

[The fixture](pilot-cases.json) fixes the original sample so later annotations cannot alter its expected sets. The sample covers the 18 [field examples](field-effects.md), all ten primary styles, all three script modes, event dependencies and vanilla references. Each example was sampled in the WebGL renderer at five times with diagonal, front and high cameras. For this pilot, color is assigned from rendered frames.

Each test query is a list of pre-segmented terms. Within one term, match the union of matching labels, IDs and aliases. Intersect terms and expand a compound phrase such as 장판 into both ground and area. Keep zero-match cases to catch overbroad classification. The tests measure classification and translation consistency on these 50 records. See [reference search](search.md) for the separate ranking and cross-engine tests.
