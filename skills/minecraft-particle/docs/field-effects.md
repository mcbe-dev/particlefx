# Making reusable effects for ParticleFX

Use this guide for an open brief such as “이런 식으로 더 만들어봅시다”. The examples below are self-contained Python recipes in this repository. They work without the chat history, private review files, or a batch generator. The user’s current request takes priority over these defaults.

## Choose what the server will call

Write one sentence in Korean before drawing. Name the trigger, where the caller places it, what changes, and how it ends. For example, “출혈 틱에 대상 발 위치에서 호출하면 상처에서 떨어진 핏방울이 바닥에 닿아 튄다.” Decide who needs to see it. A caster reads a wave ahead, an observer reads a mark above a head, and both can read a hit at a target.

1. Search the [library](../library/) by use, silhouette and movement. Read the two closest recipes including their frame data. A new palette on an existing landing, explosion or arrow is rarely a new use. Check pending drafts too.
2. Choose the smallest action that still reads clearly on its own. For a projectile hit, start where it landed. Let the server handle the throw, damage and targeting. For an entity animation, choose a single contact such as a heel touching ground. For a cast, start within reach. Pick one identifier, and use an event child only when two layers really need different behaviours.
3. Plan the strongest frame at actual block size, then draw how the pixels arrive and leave. Test the effect without the title. If you need the title to tell a heal from a curse, change the silhouette or motion.
4. For an open batch, start with about 8–10 distinct uses. Try a small state signal, a body effect, a release or recovery, a ground mark, a contact reaction, a creature or loose material, an area fill and a forward action. Vary where the eye looks and how the motion ends. Avoid ten different spells with a central prop, a ring and the same falling dust.

### What the reviews established

In the Skill Atlas and Dungeons reviews, 51 of 236 proposals were ultimately accepted. Of the 25 selected for revisions, 21 passed after changes. Both subsequent field batches passed, 7 of 8 on the first look in the first batch, the remaining one after centering, then 10 of 10. These are observations from different briefs, not a prediction or a fixed style quota. Treat the explicit corrections below as stronger evidence than tag counts or a guess about a rejection.

| Feedback | Apply it on the next draft |
|---|---|
| 핏빛 낙인 and 귀환 표식 lost the thrown dagger. 공중 구속살 kept the rising hit. 현기증 kept the head orbit. | Remove the unwanted phase, its leftover tiles and its empty delay. Move the origin to the receiver. Retain the original quality and timing of the useful part. |
| 별빛 보관함, 마도서 현현 and 뇌광 감시탑 worked after the central object went away. The bow and rifle revisions still failed. | Leave room for actual equipment and entities. A flat object seen from other angles is especially risky. |
| 영구동토 토템 worked once the seal drew progressively, a solid totem grew from it, and snow continued. | Keep a complex structure when the construction itself is the action. Inspect all faces, including the first cycle. |
| The user disliked both stretched high-detail art and coarse redraws. A pixel reveal was once mistaken for a request to simplify the completed picture. | Preserve the detailed final frame. Animate a mask across those pixels. Redraw extended spikes, shields, books or walls at their full in-world proportions. |
| A slash looked like a projectile from the side. A wave changed direction with the viewer. Feet and arrows faced backwards. | Check displacement against the cutting edge, crest, toe or arrow tip. Rotate the effect with the caster. Keep the camera fixed. |
| Two strands of 상처 봉합 orbited 0.35 blocks forward and the second began 0.305 seconds late. | Center on the body axis, interleave left and right births, start each pair together, and offset only the final contact. |

## Choose a working example

Each link goes to a reviewed recipe. Borrow the motion constraint or the drawing technique and make new art. A player model in the viewer provides scale. It does not bind a game particle to a moving entity.

| Use | Approved example | What to inspect |
|---|---|---|
| Silence | [침묵](../library/quiet_lock.py) | One readable bubble and one delayed diagonal. Hold long enough to recognize. |
| Detection | [은신 발각](../library/watchful_gaze.py) | One camera-facing icon at about 2.2 blocks. The eyelid opens, the pupil looks both ways, the eye closes. |
| Root | [그림자 발목덫](../library/night_fetter.py) | Four low hooks approach the legs. The body remains readable from above. |
| Paralysis | [감전 경련](../library/nerve_static.py) | Several angular silhouettes trade places between shoulder and knee. Let the arc break between pulses. |
| Cleanse | [해주](../library/hex_shed.py) | Dark chips turn white and detach in a travelling band. The material change explains the cure. |
| Recovery | [상처 봉합](../library/mercy_stitch.py) | Matched pairs turn around the same vertical axis. The contact glint sits just outside the chest. |
| Surface signal | [발소리 감지](../library/echo_step.py) | Two mirrored ripples, two pulses and a small floor clearance. Keep the arc centers aligned. |
| Step | [풀꽃 자취](../library/bloom_step.py) | One footfall per call. Pin each stem to the same baseline across every frame. Petals fall before stems. |
| Damage over time | [출혈](../library/crimson_drip.py) | Use the same time threshold for floor contact and the change from drop to splash. |
| Target impact | [균열 상흔](../library/rift_wound.py) | One legible slit with chips pulled into it. No lead-in weapon or projectile. |
| Material break | [유리 파쇄](../library/prism_spall.py) | Instant fragments take stable random directions. Changing shard edges sell rotation. |
| Dodge | [밤나방 분산](../library/moth_escape.py) | Animate folded and open wings while the silhouettes leave the body. Keep the eye corridor clear. |
| Death | [떠도는 넋](../library/stray_wisps.py) | Three different rise times, swaying tails, a brief blink and a dissolving tip. |
| Area recovery | [민들레 숨결](../library/seed_breeze.py) | Low pollen gives the area, floating seeds give the wind direction. |
| Area fill | [무지개 거품](../library/foam_fizz.py) | Vary radius, height and pop time. Break the rim at pop. Avoid a uniform line of spheres. |
| Underground travel | [모래 잠행](../library/burrow_run.py) | Each ridge lifts, breaks into pebbles, and lands while the next ridge advances. |
| Directed attack | [홍옥 가시길](../library/ruby_quills.py) | Start near the feet and stagger the two sides. Read the advance in first person. |
| Split wave | [물살 가르기](../library/split_current.py) | Linked crest pairs travel along +Z. Opposed normals and mirrored UVs preserve outward curl from either side. |

## Build a new recipe

For a first attempt, copy the closest recipe into `candidates/<new_name>.py`. Change its docstring, identifier, texture path, tags, timing and art. Use `mcfx:<new_name>` and `textures/particle/mcfx/<new_name>`. Confirm the name is unused. Never run an old batch generator over approved files.

- **Scale.** Start near 16 visible pixels per block. A 0.5-block bud needs roughly 8 painted pixels across, even on a 16-pixel tile. With a square tile of side S and scale K, each billboard half-size is S × K / 32 blocks. The visible width of W painted columns is W × K / 16. Count padding separately. For a foot mark, keep the lowest occupied row fixed.
- **Palette.** Place a shadow on the underside, a midtone across the main mass, a narrow light edge and a few hot pixels. Use contrasting material colours for a state transition. Compare at normal zoom over the checkerboard. A bright outline around every edge can flatten the object. A numerical palette limit cannot fix a weak silhouette.
- **Frame story.** In the compact examples, `TILES` contains a left offset, top offset and rows of characters. A dot is transparent. `sprite` maps the remaining characters through `COLORS`, then `strip` stacks frames. Keep a transparent margin, set UV height to tile height × frame count, and verify every selected frame is in range. Use different poses, missing clusters, snapped strands or a broken rim. Keep a scar full-size while pixels crack out from the center. Reverse only the layers that actually retract.
- **Origins.** Spawn at feet by default for a body effect, at the receiving floor for a ground effect and at the precise contact point for a recipe drawn relative to contact. Keep `PREVIEW.floor` separate from actual particle offsets. Use `body=True` for effects needing the model, `False` for free-standing material or ground patches. A mark over one's own head can legitimately be absent in first person.
- **Time.** Use one instant emission for a symbol or a simultaneous burst. Use stable per-particle random values to vary a burst. For an ordered row, schedule each reveal after its slot exists. With indexed steady births, several particles can share a birth time. Test the first cast and repeats at different frame rates. Set the emitter lifetime and particle budget to cover the last slot. Leave enough time for the last visible frame before the next preview loop.
- **Axes.** For a path with local lateral x and forward z, follow the existing yaw convention in `split_current`. Use camera-facing art for freely drifting particles. For a directional blade, crest or floor, keep the plane in the world. A sprite that changes its travel direction when the viewer walks around it needs a new orientation. See [billboard expressions](style.md#bedrock-billboard-expressions) before exporting.
- **Center test.** At equal progress before convergence, the mean x and z of each symmetric pair should equal the intended center. Verify at yaw 0° and 90°. Check both the early and late pairs. A forward offset to reveal a contact through the model belongs only to the last phase.

### Before handing off

Use the [live review workflow](live-review.md) from the repository root. Write the [metadata companion](metadata.md) beside each draft before review. For independent batches run `python skills/minecraft-particle/tools/fx.py check candidates/<name>.py` and `python skills/minecraft-particle/tools/review.py out/<batch>.json`. Use the same Field-Live file for ongoing rounds. Test at phone width. Inspect first appearance, the strongest frame, breakup and the next loop. Fix clipping by changing the trajectory. Keep the original four cameras. Check copied JSON against identifiers, including after changes to the list.

Keep a private mapping of identifier, reviewed revision, verdict and correction. When incorporating feedback, carry a generalizable correction into these examples or [the style guide](style.md). Preserve the parts that passed. Do not infer that an unexplained rejection bans a colour, theme or entire technique.

## Publish an approved selection

This repository's maintainer wants publication on every approval. When part of a batch passes, release those entries before continuing the next batch. A request to hold publication overrides this default. Other projects using this skill need their own publication instructions.

1. Match the full identifiers to the reviewed revision. For [rolling reviews](live-review.md#rolling-queue), use the frozen paths from `rounds.py plan`. Compare the exported particle JSON, PNG and [annotation](metadata.md) with the reviewed payload. For older frozen items without metadata, use the [legacy procedure](live-review.md#build). Run `python skills/minecraft-particle/tools/fx.py accept <reviewed-path>.py` for each approved recipe. Verify both the library and metadata copies. Preserve all unrelated changes.
2. Check `git status -sb` and `git fetch origin main`. Stage the approved library and metadata paths, required dependencies and the verified README count. The public build lists only library entries and excludes internal children. Use `python web/build.py --drafts` for local previews. Derive the count from a clean production build. Keep private HTML, backups, pending variants and rejected files out of the commit. Inspect the staged diff.
3. Test the release commit in a clean checkout when the workspace has other drafts. Follow [the Pages workflow](../../../.github/workflows/playground.yml) with Python, Pillow, Node and these commands from the repository root.

   ~~~sh
   python -m pip install "jsonschema>=4.18"
   python skills/minecraft-particle/tools/test_catalog.py
   python -X utf8 skills/minecraft-particle/tools/test_rounds.py
   npm ci --prefix web --ignore-scripts --no-audit --no-fund
   node --test web/renderer.test.js web/optimizer.test.js
   python web/parity.py
   python web/build.py --with-codecs
   python web/search_parity.py
   ~~~

4. Check that the commit descends from current `origin/main` and contains only intended changes. Push with `git push origin HEAD:main`. If main moved, integrate the approved change on top of it and repeat the checks. Never force-push.
5. Check the GitHub Actions `playground` run for the pushed SHA and confirm the new identifiers and count on the [public playground](https://mcbe-dev.github.io/particlefx/). Report a pending or failed deploy separately from the local acceptance. A successful push alone does not establish that the public page changed.
