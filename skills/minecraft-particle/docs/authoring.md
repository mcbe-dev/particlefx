# Authoring with the shared renderer

Use this workflow inside the ParticleFX repository. Start with a trigger, the viewer who must understand it, the emitter location, scale in blocks and a target duration. For a standalone skill without the web project, use the Python render command and identify which views remain unchecked.

## Interpret audit results

Use `fx.py audit candidates/your_effect.py --repair --out out/audit-fix` for a trusted recipe. With a correction, the tool checks a copy, samples it at both frame rates and saves `repaired.particle.json` alongside the manifest. Inspect `repair.changes` and `repair.passed`. Only PNG dimensions in the billboard UV declaration and a misspelled custom direction mode with a three-component vector are corrected. Confirm the intended UV scale, update the Python source yourself and repeat the checks. The source stays untouched. Without a correction there is no repair entry.

Read `quality.peak_sprites` and `quality.peak_coverage` alongside the sampled images. The audit flags 250 live sprites, peak coverage below 0.08%, frames at least half covered and 40% obstruction of the central fifth in first person. It checks empty UV rectangles, late starts and abrupt drops. Yaw references trigger the turn check at default yaw. Review `quality.related` for identical artwork or matching motion components with at least 90% silhouette overlap on a 16×16 mask. These are prompts for inspection. Intentional shared textures, pauses and flashes are common. Only the maintainer decides reference value.

## Apply feedback before drawing

Run `python skills/minecraft-particle/tools/fx.py feedback slash --json` to find relevant checks, exceptions and approved examples. Omit the topic to list them all. Read the source correction, then use the example as a starting point. The example illustrates a technique and may come from a different review. The current brief takes priority.

For private analysis only, add `--local out/rounds/index.json`. This counts closed decisions and archived revision requests with matching revisions separately from the curated checks. A request enters the history when a new revision replaces the reviewed version. Pending votes stay out of the totals. Add `--match ring` to search local names, titles, groups, origins and descriptions. Add `--reason similar` to limit the set to decisions that selected that reason. The positional topic selects public guidance independently. The private summary groups reasons by verdict and suggests a check for each one. A single vote can have multiple reasons. Add `--show-notes` to group explicit notes by verdict and normalized whitespace locally. Repeated wording is a lead for human review. Never infer a missing reason from a verdict. Never pass private notes to the public build or copy them into prompts for other users.

To preserve a reusable correction, confirm its scope with the reviewer and record a public summary in the relevant guide. Update [feedback.json](../feedback.json) with the source, a check, an exception and a public example. Run `python skills/minecraft-particle/tools/test_feedback.py` to validate links and private-data isolation.

## Set up once

From the repository root with Python 3.10+ and Node.js 20+ run the following commands. The capture tool runs Chromium locally and does not need a running web server or game.

~~~sh
python -m pip install "Pillow>=9.1" "jsonschema>=4.18"
npm ci --prefix web --ignore-scripts
node web/node_modules/playwright-core/cli.js install chromium
~~~

Use trusted recipe files. Loading a recipe executes its Python code. Keep draft and review files outside the public build.

## Choose a reference

Here is a complete study of two approved attacks. Run it before changing a recipe.

~~~sh
python skills/minecraft-particle/tools/fx.py search "shape:slash element:wind" --strict --limit 3 --json
python skills/minecraft-particle/tools/fx.py inspect gale_cut --json
python skills/minecraft-particle/tools/fx.py similar gale_cut --limit 5 --json
python skills/minecraft-particle/tools/fx.py techniques gale_cut --json
python skills/minecraft-particle/tools/fx.py compare gale_cut claw_rend --at 0.15,0.25,0.35,0.45 --seed 42 --out out/study
~~~

Open `out/study/compare-diagonal.png` and `compare-first.png`. Trace the leading edge across columns. In the diagonal view, Gale Cut carries a continuous band across the body. Claw Rend separates the motion into narrow strokes. Choose which feature matters to the request. Read the source and check the textures before deciding how to reproduce that behavior.

For other briefs, change the search terms and references. Use [the search guide](search.md) and [the illustrated examples](techniques.md). Only the featured examples have a full technique guide. Check each reference's script requirements and child effects.

## Make and measure a draft

Replace `your_effect` with the actual file stem. Put the Python source and [metadata](metadata.md) together. For a rolling review use the paired paths in the assigned round directory.

~~~sh
python skills/minecraft-particle/tools/fx.py check candidates/your_effect.py
python skills/minecraft-particle/tools/fx.py preview candidates/your_effect.py --model player --frames 8 --seed 42 --out out/draft-v1
python skills/minecraft-particle/tools/fx.py audit candidates/your_effect.py --frames 16 --seed 42 --out out/audit-v1
~~~

1. Open the texture and the labeled sheet. Check the first readable frame, the strongest silhouette, the end and the transition into the next loop. Compare the result with the request while the name is hidden.
2. Read `quality` in the audit manifest. Open the reported frames and the corresponding `slow/` files. Look at the actual simulation times. Directional effects can be sampled with `--check-yaw`. For a link try `--model two --path still --span 4` and a second run with moving endpoints. Verify an event effect through its child lifetime.
3. Narrow the sample window with `--at` when the effect is brief. Use `--seconds` to cross a repeat boundary. If a model hides the subject, compare the same time with `--transparent`. A warning calls for inspection. A clean report cannot establish visual quality or Bedrock compatibility.
4. Identify the specific frame, camera and observed problem. Change the responsible parameter, then repeat the same samples and seed. Also try another seed for random patterns. Keep the first output folder so the evidence survives.

For a revision to an existing effect, compare the library name and the draft path. The two versions may have identical identifiers.

~~~sh
python skills/minecraft-particle/tools/fx.py compare gale_cut candidates/gale_cut.py --seed 42 --at 0.15,0.25,0.35,0.45 --out out/revision
~~~

For an independent new design, compare with the closest reference and explain the intended difference. For a change between two unpublished drafts, supply the paths to the two saved versions. Check the strongest frame in Free and 3-view in the [private build](../../../README.md#author-and-verify).

## Hand off for human review

Summarize the result in a few lines. Include the full identifier, intended trigger, which change was made, the most informative camera and timestamp, any remaining warnings and whether a Bedrock test occurred. Give the reviewer the [private live HTML](live-review.md) with its working verdict controls. Keep diagnostic sheets private. Apply the maintainer's explicit verdict to the exact reviewed revision.

## Prompts to copy

### New effect

> Create a Bedrock particle for [trigger] at [origin], about [scale] blocks across, lasting [duration]. The most important view is [camera]. Use the Minecraft particle skill. Find and compare two approved references, then describe one technique you will reuse and what will make this effect distinct. Write a draft and bilingual metadata. Run the checks, inspect synchronized WebGL views and correct visible problems. Deliver the private live review and state what still needs in-game verification. Keep the draft private until I approve it.

### Focused revision

> Revise [identifier] to change [specific property]. Preserve [details to keep]. Compare the original and the draft with the same seed, view, scale and playback times. Check the change from [camera] near [seconds] and from a second angle. Report the visible difference, retain the prior version and give me the updated private review.

### Review an existing effect

> Inspect [identifier or trusted recipe path] without changing it. Check the source, expected origin and script requirements. Render front, diagonal, top and first-person views. Run the visibility audit and inspect the individual frames behind its warnings. List confirmed issues separately from stylistic choices, give the view and time for each issue, and explain which findings need a Bedrock test.
