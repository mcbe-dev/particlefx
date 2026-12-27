---
name: minecraft-particle
description: Make Minecraft Bedrock particles (pixel texture plus particle JSON) in code that look like vanilla ones, using a library of approved recipes and a render, look, refine loop. Use when someone wants a Minecraft particle or resource pack effect ("a blue soul flame", "falling autumn leaves", "a healing sparkle"), wants an existing Bedrock particle to look more vanilla, or wants to calibrate a new recipe against Mojang/bedrock-samples and add it to the library.
compatibility: Python 3.10 or newer with Pillow 9.1 or newer. Catalog builds, checks and reviews need jsonschema 4.18 or newer. WebGL capture uses the full repository, Node.js 20+ and Playwright Chromium. Tested on Python 3.15 with Pillow 13.0.
---

# Minecraft particle

Each public particle has a Python recipe and a bilingual [metadata file](docs/metadata.md). In the recipe, `texture()` draws the sprite strip in code and `PARTICLE` is the source for the Bedrock particle JSON. Use `fx.py export` or the playground download to get the compiled file. Copying the source dict skips the [billboard compilation step](docs/style.md#bedrock-billboard-expressions). Everything in `library/` was approved by the user, so start from it. Recipes with a `REFERENCE` were also compared with that vanilla particle.

Follow the [WebGL authoring workflow and prompts](docs/authoring.md) for reference selection, draft checks and revision comparisons. Read `docs/style.md` before drawing or choosing numbers. It has the measured vanilla style and the JSON rules.

For new batches and revisions, read [field effects](docs/field-effects.md) first. It records the project's preferences, eighteen approved examples, common reasons for revisions, and how to turn a brief into a playable effect. For an open request such as “더 만들어주세요”, use the mix of roles there and check the existing library for duplicates. Keep the user's current brief in charge.

For two-point effects, [choose how the link changes length](docs/style.md#choose-how-a-link-changes-length) before drawing. Use whole repeats with a small width adjustment for instant connections with protected ends. Feed a travelling chain from the source at fixed spacing.

Commands below use `tools/` for this skill's own `tools` folder. Work in the user's project and keep drafts in `candidates/`.

For combat work, apply each correction to the open variants and record reusable guidance immediately in [the combat checklist](docs/style.md#review-a-combat-effect). For every draft or revision, deliver a standalone **live HTML review** using the particlefx renderer. Follow [the review workflow](docs/live-review.md). Generate GIFs only on request. Keep review files out of project history and the public site unless explicitly requested.

## Make a particle

1. State the trigger, emitter origin, scale in blocks, direction and duration. Identify who needs to read the effect. For a collection, vary the use cases across ground marks, hits, movement, projectiles and body effects.
2. Find [references](docs/search.md) with `python tools/fx.py search "style:trail" --json` and `python tools/fx.py similar gale_cut --limit 5`. Use `inspect` to check requirements and evidence. The first index build needs jsonschema 4.18+. For a basic style list use `python tools/fx.py list --tag trail`. Read the closest recipes and their textures. From the repository root use `python skills/minecraft-particle/tools/fx.py compare gale_cut claw_rend --seed 42` with the chosen IDs and inspect the output sheets. Use `fx.py techniques` for [annotated examples](docs/techniques.md). See [the review checklist](docs/style.md#review-in-the-playground) before choosing the camera mode or drawing the first frame.
3. Work in `candidates/<name>.py`. Set the identifier, texture path, `PREVIEW` and `TAGS`. Describe the visible result with one primary style followed by any other matching styles. Source, prefix, age and approval state stay out of the tags. Use original or CC0-compatible textures and behavior. Keep sprite credits intact. Add a bilingual [annotation](docs/metadata.md) in `candidates/<name>.meta.json` for every visible recipe. Describe the rendered effect and a specific reusable technique. Keep public UI text in English.
4. Run `python tools/fx.py check candidates/<name>.py`. Use `--recipe-only` only during early iteration. Before review verify both files together. Use `python tools/fx.py render candidates/<name>.py --seeds 5 --stills 12` for the sprite sheet and random layouts. The offline preview simplifies directed faces. In the repository run `python skills/minecraft-particle/tools/fx.py audit candidates/<name>.py --seed 42` and inspect the affected frames, including the slower run. Distinguish intentional cropping from a visibility problem.
5. In the particlefx repository run `python web/build.py --drafts` from its root. Open `out/drafts.html`, select the draft and inspect the first play, repeats and disappearance. Use both 3-view and Free. Compare against the user's exact camera settings when fixing a report. If using a standalone skill without the web project, state which views remain unverified.
6. Fix the most visible problem, render again and compare the same moment and angle. Keep the seed fixed and compare the original name or saved source with the revised path. Report the camera, timestamp and remaining limitations. Keep previously approved details stable. When asked to adjust just one property, preserve the rest. Build the numbered review with `python tools/review.py out/batch.json`. Start in synchronized 4-view and test playback, verdicts, reload and copy at phone width. State the renderer used and any limitations.
7. Use web review for these proposals. For requested in-game checks use bedrock-mcp, export with `python tools/fx.py export candidates/<name>.py --out <resource pack folder>` and compare the same effect, scale, time and camera. Spawn foot-based effects at `~ ~ ~`. Supply host variables through the caller when needed. Record what was actually tested.
8. Keep pending variants separate. Only after explicit approval, run `python tools/fx.py accept <reviewed-path>.py`, verify both the library and metadata copies. In this repository [publish each approved selection](docs/field-effects.md#publish-an-approved-selection) immediately to `main` and verify the live site. Do this even when other entries are still being revised, unless the user asks to defer. A successful build or a preview without feedback does not imply approval.

For a particle that marks a status effect or a state on a body, first look at the game's own icon for it (`resource_pack/textures/ui/*_effect.png` in Mojang/bedrock-samples, cloned to a temp folder) and draw the same subject in your own pixels. When the game has no icon for the state, pick the one object people link with it (a beer mug for drunk) and give it a small story. Then build `PARTICLE` with `tools/status.py`: `film()` reads frames drawn side by side as text, `drift`, `hover` and `orbit` give the motion around a body, and `effect()` returns the JSON. For a small plain version, draw one sprite of 5 to 9 pixels in two to four colors, pass it to `bloom()`, which adds the small first frame and the faded last frame, and use `simple()` in place of `effect()`.

Four CC0 sprites by JannisX11 from Snowstorm are in `sprites/snowstorm/` (ball, dirt, leaves, magic), used by the `snowstorm_*` recipes in the library. To use one, build the recipe with `load()` and `particle()` from `tools/snowstorm.py`, import `CREDIT`, and name the source in the docstring. `SOURCE.md` there has the origin and license. Add another third-party sprite only when its license allows it, with the same record.

What to look for:

| You see | Fix |
|---|---|
| Blurry or vector look | Fewer colors, hard steps, opaque or empty pixels only |
| A solid blob | Break the outline, open holes, drop a few pixels |
| It looks bigger than vanilla | `size` is half the width in blocks: 0.1 is a sprite 0.2 blocks wide |
| Copies move in step | Vary size, lifetime and speed with `variable.particle_random_1` to `_4` |
| It pops out of existence | Choose a release that fits the material. See the review checklist |
| Right color, but nobody could name it | The outline has to say it alone. Draw one large clear shape, then add small bits around it |
| Copies pile up on each other | Spawn fewer, or raise `every` until one round ends as the next begins |
| Only fragments appear in game, or several faces lie flat | Check the exported size, UV and direction expressions for reads of shared update variables. Compare the first cast with the next in Bedrock |
| A floor or lid disappears from above | For a horizontal `direction_z` surface visible from above, use `[0, -1, 0]`. Keep the position offset separate |
| It vanishes on one half of the preview | Add a darker or lighter step at the edge |

## Calibrate against vanilla

Use this optional workflow when the user asks for a vanilla match.

1. Get the reference: `gh repo clone Mojang/bedrock-samples <temp folder> -- --depth 1 --filter=blob:none --sparse`, then in it `git sparse-checkout set resource_pack/particles resource_pack/textures`.
2. Pick the target and set `REFERENCE = "minecraft:<identifier>"` in the candidate. Set `PREVIEW` to match how the game triggers it.
3. Study the target's silhouette, color steps, frame story and numbers. Draw your own sprite with the same traits. Never copy its pixels, read its PNG into the recipe, or trace it.
4. Run `python tools/compare.py candidates/<name>.py --samples <temp folder>`. It prints each measurement with its limit and writes `out/compare/<name>.png`, `<name>.gif` and `board.gif` with vanilla on the left.
5. Open the PNG after every run. The numbers catch wrong size, color, area and motion. They do not see an ugly sprite, so your eyes and the user decide.
6. Write the [annotation](docs/metadata.md), run the full recipe check and show the user the comparison and ask for a verdict on each candidate. Passing the limits is not approval.
7. For each one the user passes, run `python tools/fx.py accept candidates/<name>.py`. For each one they reject, change what they named and compare again.
8. When a verdict teaches something general, add it to `docs/style.md` as a present-tense rule.

Mojang's files fall under the Minecraft EULA. Keep the checkout and `out/compare/` out of commits and out of anything published.

## Recipe format

| Name | Meaning |
|---|---|
| docstring | One line shown by `fx.py list`: what it is and what it suits |
| `TAGS` | Ordered list of styles, for example `["trail", "burst", "glow"]`. The first sets the shelf in All. Existing recipes also have a shared index in `tools/styles.json`. |
| `texture()` | Returns the RGBA image, usually `strip(frames, width, height)` from `pixels.py` |
| `PARTICLE` | The source particle dict. Keep particle update assignments simple so the exporter can compile each billboard expression independently |
| `PREVIEW` | How a host triggers it: `every` seconds, `burst` emitters, `variables`, view `width` and `height` in blocks, `floor` for the emitter's height above the ground, `body: True` to stand a player at the emitter, and `front` for how many blocks before the body's center a hit lands in the playground's 3D view. The bottom fifth of `height` is ground |
| `SECONDS` | Preview length. Two rounds of `every` show whether repeated spawns pile up |
| `REFERENCE` | Vanilla identifier used by `compare.py` |
