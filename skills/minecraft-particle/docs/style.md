# Vanilla particle style

Counts come from the 194 particle files in Mojang/bedrock-samples v1.26.70.3.

## Sprites

- 8x8 is the default frame. Use 16x16 when the sprite has a face or a story (soul, campfire smoke, sculk), 32x32 for shockwaves (gust, sonic explosion) and 3x3 for petals.
- Pixels are opaque or empty. The large explosion and the round glow in the shared sheet are exceptions.
- Most dedicated textures have 2 to 11 colors, counting transparent. An 8x8 sprite has 3 to 5.
- Colored sprites go from a pale core to a saturated edge, with the darkest or reddest step at the tip or the lower right. Light comes from the top left.
- Sprites meant for tinting are white with one or two light greys. The color comes from `particle_appearance_tinting`.
- Outlines are uneven. Smoke and dust have holes and loose pixels. Hearts, flames and drops have none.
- Lines are one pixel thick with no doubled corners. Turns of a spiral leave one empty pixel between them.

## Frame stories

- Smoke: a ragged puff loses pixels until one is left. The sprite size stays constant.
- Explosion: a dot swells to a disc, a hole opens off centre, and a crescent thins out.
- Spell: an arc winds into a spiral, then the outer end is eaten until a curl is left.
- Spark: a small cross grows into an X, then flickers.
- Soul: a brown husk burns from below with a cyan edge, then a white spirit leaves through the top.
- 85 of 194 files use a flipbook. In the ones studied here it has `stretch_to_lifetime`, so every particle plays the full story whatever its lifetime.

## What approved recipes show

- Hard pixels in two greys pass for a soft vanilla explosion (`blast`). Partial alpha is not needed for a puff.
- A sprite may have its own silhouette and still look vanilla when its frame size, filled area, color steps and frame story match (`soul`, `spell`, `heart`).
- Motion carries most of the likeness, so take sizes, speeds and lifetimes from the closest recipe before inventing any.
- Puffs and clouds stay at 8x8 even when they are 0.4 to 0.6 blocks wide. At 16x16 the pixels are too fine and the cloud reads as a bush.
- A ring burst is about 1.5 blocks across (`frost_nova`). At 2.6 it is too big for one hit.
- A particle that stays in one spot, such as a flame, is shown and spawned one at a time. Set `every` in `PREVIEW` to about its lifetime, because copies stacked on one spot turn into a smear.
- When the game already has an icon for the idea, such as `textures/ui/<name>_effect.png` for a status effect, take the subject and colors from it, because players know that picture. Draw your own smaller sprite and never copy or scale down its pixels.
- A face, an eye or an object with an outline needs 10x10 or 12x12. Keep one pixel at about 1/30 block, so a 12 pixel sprite has a `size` of 0.2.
- A slash or other hit mark on a body is about 0.3 blocks long. At 0.6 it covers the body.
- An 8x8 sprite is best placed by hand as rows of letters. Use code for frames that grow, crumble or open (`smoke`, `blast`, `crit`).

## Effects without a vanilla model

- Lightning is long straight strokes with sharp reversals: a steep stroke one way, a short flatter one back, repeated. Thin curly lines that spread from the center read as roots or a splat, whatever their color.
- Vanilla has no lightning texture or particle to copy. Its electric spark is one 8x8 white plus with grey ends, 0.2 to 0.4 blocks wide, and the bolts in its storm icon are one-pixel white stair steps.
- A large composed sprite keeps large pixels: one pixel is 1/16 block, the same as on a block face. A bolt one block wide and 1.5 tall is 16x24 (`lightning_hit`). At 48x64 over the same area the pixels are too fine to look like Minecraft.
- At that size a stroke is two white pixels plus one colored pixel on the lower side, and each stroke moves one pixel sideways per row. Place it by hand as rows of letters. A generated line comes out lumpy.
- Small arcs are three to five pixels with one jog, without an outline. Draw each by hand, because a rotated or mirrored template looks like letters or brackets.
- A strike has one main bolt that ends in a small star at the hit point. It flashes white with a colored edge, dims for a frame or two, strikes again along another path, then leaves short arcs that jump outward. The whole thing takes about 0.5 s.
- When the parts of a short effect must line up, draw the whole effect into one large sprite and spawn one particle, as `frost_nova` does. Put two to four variants side by side in the texture and pick a column with `variable.particle_random_1` in `base_UV`. Loose particles at random angles land in a different, often bad, layout each time.
- For a parry or splash, give each spark or drop its own path in X, Y and Z. Check the burst from the side and above as well as the front.
- One flat sprite cannot wrap around a body. Use many small particles on a ring with `particle_motion_parametric` (`chain_bind`). For a connected shape such as a chain, spawn them with `emitter_rate_steady` and set `max_lifetime` to the total time minus `variable.emitter_age`. Each particle then knows its place in the line from its lifetime, and all of them share one clock for the squeeze and the burst.
- The preview draws a particle at the body's center in front of the body. In game the body can hide it, so spawn a hit effect at the point of contact on the side facing the attacker, and tell the user that.
- Two kinds of sprite in one emitter go in two texture columns, picked the same way. A random pick cannot promise how many of each appear.
- Ambient life such as fireflies, dust or spores needs few particles in a wide space: about 8 to 10 alive over 4x4 blocks, 0.15 to 0.3 blocks per second, 4 to 7 s each. Let them wander with sine and cosine in `linear_acceleration`, each with its own rate from the random values (`fireflies`).
- A blink is drawn in the frames: bright, dim, one dark pixel, and again. Two blinks in one strip keep the rhythm from looking like a single fade.
- Around a head, the ring sits about 2 blocks above the feet with a radius of 0.5. The body is 1.8 blocks tall. Keep the ring clear of eye height, about 1.6, so it does not cover the first person view.

## Numbers

| Kind | `size` (half width, blocks) | Lifetime (s) | Motion |
|---|---|---|---|
| Flame | 0.1 to 0.2, shrinking 0.1 per second | 0.6 to 2 | none |
| Smoke | 0.1 | 0.4 to 1.4 | up at 1, acceleration 0.4 |
| Heart | 0.2 to 0.3 | 0.2 to 1.5 | up at 2.5, drag 5 |
| Crit | 0.1 to 0.15 | 0.2 to 0.5 | speed 2, gravity -10, drag 10 |
| Spell | 0.125 | 0.85 to 1.35 | up at 0.55 to 1.65, sideways pull grows with age |
| Soul | 0.1 to 0.2, growing 0.2 per second | 0.6 to 2.2 | up at 0.5 to 1, acceleration 0.4 |
| Petals | 0.05 or 0.075 | 15, or until landing | gravity -0.3, slow spin, drift grows with age |
| Explosion | 1 | 0.3 to 0.5 | none |

Fast start with high drag gives a pop. Low gravity with growing drift gives a leaf.

## JSON rules

- Use your own namespace in `identifier`, never `minecraft:`.
- Materials: 167 files use `particles_alpha`, 26 `particles_blend`, 1 `particles_opaque`. The preview follows Wintersky: `particles_alpha` cuts pixels at half alpha and ignores tint alpha, so use `particles_blend` to fade. How the game treats soft pixels in `particles_alpha` has not been tested here.
- `facing_camera_mode` is `lookat_xyz` in 176 files.
- `particle_appearance_lighting` is in 140 files. Leave it out for things that glow, such as fire and souls.
- `texture_width` and `texture_height` match the image, so `uv` values are in pixels.
- A one-shot uses `emitter_lifetime_once` with `emitter_rate_instant`. A particle the game emits one at a time uses `emitter_rate_manual`. For a particle spawned by a script or `/particle`, prefer `emitter_rate_instant`, which states its own count.
- MoLang angles are in degrees. `Math.random` is rolled again on every evaluation, so use `variable.particle_random_1` to `_4` for a value that stays fixed for one particle.

## Review in the playground

### Design for the game camera

- Sketch the footprint and working height in blocks before choosing sprite dimensions. A player wrap should cover its intended span, such as the full 1.8 blocks for Chain Bind. Check both shoulders, the legs, the closing seam and the speed of the first wrap. A one-block trap should stop at one block.
- Use camera-facing sprites for loose sparks, smoke and drops. A ground mark, sword path, chain or cube has a world orientation. Check it from the front, diagonal, above and behind. The silhouette should change with the viewpoint. A lightning cage needs legible corners and edges from above.
- Sweep a sword around the vertical axis. Inspect the caster at eye level, another player at the same height, and an elevated observer. Use 4-view for a first-person approximation. The top-left camera hides the body, looks along +Z at 1.68 blocks and uses a 70-degree field of view on the shorter axis. Keep the player preview facing forward at yaw 0. Check a second yaw separately to verify the whole path rotates. A rear orbit view is a separate test.
- Start with a continuous stepped arc. Try a small pitch adjustment if it disappears edge-on. A chain of overlapping round sprites loses the pixel outline. Intersecting rim panels can draw bright straight cuts across the arc. Check the reverse view before adding more geometry. A fixed plane can still become edge-on.
- For directed faces use `direction_z`, `direction.mode = "custom"` and a three-component `custom_direction`. Check the back face and mirror asymmetric art when reversing the basis. For arrows, compare each tip with its displacement on both the near and far halves of the path. For tracks, check toe direction, left/right alternation and the order of appearance.

### Bedrock billboard expressions

- Use simple ordered `v.name = expression;` statements in `particle_initialization.per_update_expression`. Keep inputs deterministic. Use the built-in particle random values for stable variation. Avoid state carried over from the previous update, fresh random calls and branches with side effects in values needed at draw time.
- Bedrock can draw several particles using the last update's values. The recipe loader follows dependencies backward and emits a separate `t.*` calculation ending in `return` for each affected size, UV or direction component. A temporary is local to one expression. Keep host inputs such as `v.yaw ?? 0` distinct from assigned names. Inspect the exported JSON when testing a new formula.
- On Windows Bedrock 1.26.71, a horizontal `direction_z` face visible from above uses `[0, -1, 0]`. Use the opposite sign for the underside. Keep geometric offsets and the facing sign independent. Tilted normals follow the ordinary facing rule. Check both sides, especially for floors, lids and rotating boxes.
- Leave transparent rows between unrelated atlas tiles when a moving glint samples the edge of a solid tile. Include the padding in the texture height and UV stride and keep the sampled rectangle at its original size.
- Check the first cast and a repeat. A steady emitter can give multiple particles the same birth time. For indexed geometry, inspect every face at the hold and allow multiple births per slot. Recheck the particle budget after increasing the rate.

### Keep the first-person camera fixed

For ordinary 4-view checks, keep the eye at (0, 1.68, 0) facing +Z. Fix poor visibility in the exported particle's launch offset, path, height or orientation. Check the compiled recipe at zero and 90 degrees of yaw, and preserve explicit linked coordinates. Use `PREVIEW.focus_z` only to centre exterior views. A rear exhaust or a worn effect may legitimately leave the player's field of view. Identify web captures as simulations unless the matching in-game view has been measured.

### Draw at the final scale

- Match the texel density across axes at full extension. Draw a tall ice slab or spike at its finished aspect ratio. Reveal rows or draw growth frames so the tip, bevel and highlights keep their thickness.
- Work at normal viewing size. For a book, separate the binding, paper edges, cover and clasp into small color clusters. For a bat, check warm and dark palette steps against the backdrop before changing its silhouette. Extra resolution alone cannot fix material or palette.
- Keep one readable focal shape. Avoid unrelated trim. Use isolated one-pixel accents where they support the silhouette. Compare day, dusk and dark backgrounds.

### Give each phase a purpose

- Compare the payoff with approved effects before proposing a new cast. A different projectile that ends in the same familiar impact needs a distinct gameplay cue to earn its own entry.
- Inspect large barriers at eye level. Give the repeating cell a readable material, shaded edges and a detailed focal point. Check creature silhouettes, anatomy and wing poses at flight size and in close-up before adding trails.
- For a path of platforms, let the laid section stay in place long enough to read as footing. Review the complete release from above. A short rolling run of visible tiles can look like a crawling creature. Try a shared hold followed by a coordinated break.

- Check anticipation, contact, hold and release separately. A fast bind should read quickly and still hold long enough to identify. Synchronize related parts with a shared clock. Let independent fragments vary.
- Reverse growth for retracting briars or ice. Close a flower by layer, with all petals in a layer moving together. For a scorched footprint, grow and erase cracks pixel by pixel from the center while the footprint stays fixed. Reserve uniform shrinkage for things that really contract.
- Test a cold start and at least two loops, including slow startup frames. Compare the first complete cube or chain with the second. Verify the last face can spawn before it becomes visible. Inspect gaps, stray links and lingering fragments at the loop boundary.
- Inspect thin lines at the reported camera and frame. Isolate intersecting faces first. For atlas bleed, check texture dimensions and UV bounds at every frame, leave transparent gutters around small sprites, and inspect the exported texture. Check ground coplanarity separately. Recheck both the live canvas and the GIF.

### Style vocabulary

Choose tags from what viewers see. Use the first for the dominant impression. A secondary tag should help someone find another effect with that trait.

| Style | Visible trait |
|---|---|
| burst | A sudden impact, ejection or break |
| cloud | Overlapping puffs, bubbles or haze |
| creature | A recognizable moving animal or spirit |
| drift | Loose pieces rising, falling or floating |
| glow | Bright cores, glints or light pulses |
| icon | A readable symbol, item or face |
| magic | Runes, enchantment or supernatural transformations |
| orbit | A circular, spiral or wrapping path |
| structure | A coordinated shape with edges, layers or faces |
| trail | A directional path, streak or sequence of marks |
