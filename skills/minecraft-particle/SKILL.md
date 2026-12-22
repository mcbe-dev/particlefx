---
name: minecraft-particle
description: Make Minecraft Bedrock particles (pixel texture plus particle JSON) in code that look like vanilla ones, using a library of approved recipes and a render, look, refine loop. Use when someone wants a Minecraft particle or resource pack effect ("a blue soul flame", "falling autumn leaves", "a healing sparkle"), wants an existing Bedrock particle to look more vanilla, or wants to calibrate a new recipe against Mojang/bedrock-samples and add it to the library.
compatibility: Python 3.10 or newer with Pillow 9.1 or newer. Tested on Python 3.15 with Pillow 13.0.
---

# Minecraft particle

A particle is one recipe file: `texture()` draws the sprite strip in code and `PARTICLE` is the Bedrock particle JSON. Everything in `library/` was approved by the user, so start from it. Recipes with a `REFERENCE` were also compared with that vanilla particle.

Read `docs/style.md` before drawing or choosing numbers. It has the measured vanilla style and the JSON rules.

Commands below use `tools/` for this skill's own `tools` folder. Work in the user's project and keep drafts in `candidates/`.

## Make a particle

1. Describe it in one line: shape, colors, how it is born, moves and dies, and what triggers it in game.
2. Run `python tools/fx.py list` and read the one to three closest recipes. Take the sprite technique from one and the motion from another when that fits. If nothing is close, say so, then work from `docs/style.md`.
3. Copy the closest recipe to `candidates/<name>.py`. Change the identifier, the texture path, the sprite, then the motion. Keep sizes and lifetimes near the recipe's unless the request needs otherwise.
4. Run `python tools/fx.py render candidates/<name>.py` and open `out/<name>.png`. The top rows are all the sprites. Each row under them is one random run from first to last particle, on light and dark backgrounds. `--panel 400` makes the stills larger, `--seeds 5` shows more runs, `--stills 12` shows more moments when a short beat falls between two stills.
5. Say what a stranger would call the stills without knowing the request. If the answer is not the subject, redraw the silhouette before touching anything else. Then fix the worst thing and render again. Do at least three rounds, and look at every run, because a random layout can be good in one and bad in the next.
6. Run `python tools/fx.py check candidates/<name>.py` until it says ok. A warning names something the preview does not show; pass it on to the user as untested.
7. Run `python tools/fx.py export candidates/<name>.py --out <resource pack folder>`. It writes `particles/<name>.json` and the texture.
8. Test in game when a Bedrock client is reachable: `/particle <identifier> ~ ~ ~` when the recipe's heights start at the ground or the feet, `~ ~1 ~` when it is centered on the emitter. If it was not tested in game, say so. A particle that reads host variables such as `variable.direction` or `variable.color` needs them from the script or server that spawns it.

For a particle that marks a status effect or a state on a body, first look at the game's own icon for it (`resource_pack/textures/ui/*_effect.png` in Mojang/bedrock-samples, cloned to a temp folder) and draw the same subject in your own pixels. When the game has no icon for the state, pick the one object people link with it (a beer mug for drunk) and give it a small story. Then build `PARTICLE` with `tools/status.py`: `film()` reads frames drawn side by side as text, `drift`, `hover` and `orbit` give the motion around a body, and `effect()` returns the JSON. For a small plain version, draw one sprite of 5 to 9 pixels in two to four colors, pass it to `bloom()`, which adds the small first frame and the faded last frame, and use `simple()` in place of `effect()`.

Four CC0 sprites by JannisX11 from Snowstorm are in `sprites/snowstorm/` (ball, dirt, leaves, magic), used by the `snowstorm_*` recipes in the library. To use one, build the recipe with `load()` and `particle()` from `tools/snowstorm.py`, import `CREDIT`, and name the source in the docstring. `SOURCE.md` there has the origin and license. Add another third-party sprite only when its license allows it, with the same record.

What to look for:

| You see | Fix |
|---|---|
| Blurry or vector look | Fewer colors, hard steps, opaque or empty pixels only |
| A solid blob | Break the outline, open holes, drop a few pixels |
| It looks bigger than vanilla | `size` is half the width in blocks: 0.1 is a sprite 0.2 blocks wide |
| Copies move in step | Vary size, lifetime and speed with `variable.particle_random_1` to `_4` |
| It pops out of existence | Shrink it, or let the last frames crumble to one or two pixels |
| Right color, but nobody could name it | The outline has to say it alone. Draw one large clear shape, then add small bits around it |
| Copies pile up on each other | Spawn fewer, or raise `every` until one round ends as the next begins |
| It vanishes on one half of the preview | Add a darker or lighter step at the edge |

## Grow the library

Do this when the user wants a new kind of particle calibrated.

1. Get the reference: `gh repo clone Mojang/bedrock-samples <temp folder> -- --depth 1 --filter=blob:none --sparse`, then in it `git sparse-checkout set resource_pack/particles resource_pack/textures`.
2. Pick the target and set `REFERENCE = "minecraft:<identifier>"` in the candidate. Set `PREVIEW` to match how the game triggers it.
3. Study the target's silhouette, color steps, frame story and numbers. Draw your own sprite with the same traits. Never copy its pixels, read its PNG into the recipe, or trace it.
4. Run `python tools/compare.py candidates/<name>.py --samples <temp folder>`. It prints each measurement with its limit and writes `out/compare/<name>.png`, `<name>.gif` and `board.gif` with vanilla on the left.
5. Open the PNG after every run. The numbers catch wrong size, color, area and motion. They do not see an ugly sprite, so your eyes and the user decide.
6. Show the user the comparison and ask for a verdict on each candidate. Passing the limits is not approval.
7. For each one the user passes, run `python tools/fx.py accept candidates/<name>.py`. For each one they reject, change what they named and compare again.
8. When a verdict teaches something general, add it to `docs/style.md` as a present-tense rule.

Mojang's files fall under the Minecraft EULA. Keep the checkout and `out/compare/` out of commits and out of anything published.

## Recipe format

| Name | Meaning |
|---|---|
| docstring | One line shown by `fx.py list`: what it is and what it suits |
| `texture()` | Returns the RGBA image, usually `strip(frames, width, height)` from `pixels.py` |
| `PARTICLE` | The full particle JSON as a dict |
| `PREVIEW` | How a host triggers it: `every` seconds, `burst` emitters, `variables`, view `width` and `height` in blocks, `floor` for the emitter's height above the ground, `body: True` to stand a player at the emitter, and `front` for how many blocks before the body's center a hit lands in the playground's 3D view. The bottom fifth of `height` is ground |
| `SECONDS` | Preview length. Two rounds of `every` show whether repeated spawns pile up |
| `REFERENCE` | Vanilla identifier used by `compare.py` |
