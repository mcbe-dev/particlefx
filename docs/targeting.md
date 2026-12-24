# Techniques and reference models

Use **Info** to inspect an effect, then **Preview with 2 points** to exercise its coordinate inputs. Search for `script api` to find all compatible recipes, or for a technique such as `Pixel Tiling` or `Event Chain`. The names are catalog metadata. The Bedrock JSON only contains the components and variables needed at runtime.

## Model behavior

- **None** and **Player** retain the authored animation on existing effects. The four script-driven effects use fixed endpoints or fire forward from the player.
- **1 point** moves the orange target while the source stays fixed. **2 points** also moves the blue source. Distance sets the nominal span in blocks. Live endpoints can move closer together or farther apart.
- Under **View → model**, choose a path for the reference points. **Wave** offsets the two points independently, **Orbit** rotates the pair, **Pulse** changes the gap, **Slide** moves both together and **Still** holds the markers in place. Ground effects stay level.
- **Point speed** scales only the locator motion from 0.5× to 3×. **Point opacity** fades the cubes from 100% to 0% while keeping the effect and tracking active. The shared URL stores `path`, `pointSpeed` and `opacity`. These controls are preview-only. **Motion** and **Colors** retain their values across model changes.
- Ordinary effects play at each moving locator. This visual comparison does not add targeting to the downloaded JSON.
- A snapshot samples the markers at cast time. Later movement can separate the effect from the markers. Live effects resample during playback. To compare the two, try Target Cast and Target Seek.
- In 2-point mode the 4-view eye sits just ahead of the blue cube along the source-to-target direction. The entire cube remains behind the eye, independent of marker opacity. Foot-based player effects use head-height markers at 1.68 blocks. Low paths allow for the entire wave and cube height above the floor, without lifting the underlying ground effects. Pause, speed, PNG and GIF use the same simulation. Shared links store `model=none|player|one|two` and `span`. Legacy `body=true|false` links still work.

## First-person placement

Keep the ordinary 4-view eye at (0, 1.68, 0), looking horizontally along +Z. Check the actual particle positions from that eye. Set `PREVIEW.focus_z` to frame a long cast in the exterior views only. Keep the first-person camera fixed when a cast is too close or travels across the screen.

Spawn `sonic_pulse`, `life_siphon`, `ember_rush`, `venom_lob`, `arc_chain`, `basalt_rift` and `spirit_tracks` at the caster’s feet. Pass the caster’s yaw in degrees as `variable.yaw` for other directions. Existing callers that used a midpoint should move the emitter to the caster. Life Siphon travels toward the caster. Explicit linked coordinates still set the path in Script API mode.

## Catalog review

The existing library has 174 recipes including the internal Verdant Return layer. Grapple and Twin Shackle require Script API. The following 20 accept optional coordinate input. The rest retain local coordinates because they depict single-location cues, fixed weapon geometry, formations or event layers. Their existing rendering techniques are derived from the compiled components.

| Technique | Existing recipes | Behavior |
|---|---|---|
| Offset Volley | twin_shard, meteor_pair, fox_cross, helix_wisp | Two offset launches converge on one target |
| Tiled Discharge | coil_arc | Two snaps across a moving gap, refreshed every two ticks, six blocks per strip |
| Tiled Chain | arc_chain | Two tiled legs and a central bend on a horizontal plane |
| Live Transfer | life_siphon, verdant_gift | Every two ticks, Life Siphon returns to the caster and Verdant Gift follows the recipient with a bloom. |
| Live Tether | briar_tether | Script API joins the two moving anchors every two ticks with tiled eight-block strips and crops the last strip to fit. |
| Endpoint Relay | crystal_relay, crystal_relay_cube | Sampled crystal positions, unchanged local geometry |
| Snapshot Aim | rune_bolt, sonic_pulse, triple_shot | Aimed trajectory with authored burst, rings or arrow spread |
| Ground Path | venom_lob, ember_rush, dusk_chakram | Sampled landing, dash or return path |
| Step Spacing | spirit_tracks, frost_stride | Alternating tracks or a continuous frost path spaced at roughly 0.43-block intervals |
| Range Crop | zenith_lance, zenith_trident, magma_fault | Preserves pixel density up to 10, 10 and 4.25 blocks respectively |
| Radial Crop | vigil_cross | Symmetrical crop about the midpoint, up to eight blocks |

The three drafts use **Snapshot Aim** (target_cast), **Live Pursuit** (target_seek) and **Live Tether** (electrode_link). The latter two update every tick and every two ticks respectively. **Pixel Tiling** identifies repeating discharges. **Range Crop** and **Radial Crop** keep unique illustration details within the source texture.

## Choosing how a link changes length

Choose which detail must stay fixed as the distance changes. The same two moving points can call for different treatments.

| What the viewer sees | Technique | What stays fixed |
|---|---|---|
| A discharge appears across the entire gap at once, with a distinct contact shape at each electrode | **Adaptive Tiling** | Both contact shapes and every complete repeat between them |
| A chain shoots out, catches and reels back in | **Tip-anchored feed** (`mcfx:grapple`) | The leading link and the spacing of all visible links |
| An uninterrupted bolt can end at any pixel | **Pixel Tiling** (current `mcfx:coil_arc`) | Pixel density along the strip |

### Tracking a moving pair

**Offset Volley** (`converge`) measures the horizontal direction from source to target. For an aim vector (dx, dz), use the unit perpendicular (-dz, dx) divided by horizontal range. Apply opposite signed offsets at the source. Let both offsets reach zero at impact, and include the target height in the interpolation. The script samples both entities each tick. For a fixed forward cast, spawn at the feet with `variable.yaw`. Test both paths in 4-view, especially the first-person and overhead quadrants.

### Adaptive Tiling

Use this for an instantaneous coil discharge when clipping would cut off a terminal or leave half a loop. Reserve the two end caps at their authored sizes. For the remaining length `L` and natural repeat width `p`, choose `n = max(1, round(L / p))` and draw each whole repeat at width `L / n`. Scale only along the connection. Keep the thickness and end caps unchanged. For example, five 12-pixel repeats fill a four-block interior at 12.8 pixels each. If the gap cannot fit both caps, use a short contact sprite. For moving endpoints, keep the previous count near a rounding boundary to prevent flicker.

### Tip-anchored feed

During launch and recovery, changing the repeat count and redistributing the width makes links appear in the middle. Measure backward from the moving tip at a fixed pitch and crop only where the chain enters the source. Keep this rule through the hold so the pattern stays aligned when the target moves.

Check both cases with **2 points → Pulse**. On a discharge, watch both contacts as the gap changes. On a chain, follow one link from the tip through launch and recovery. Its distance from the tip should stay constant.

## Integration

1. In **Files**, download the JSON and texture into the resource pack. Follow the texture path in the JSON.
2. Download **Script API** into the scripts directory of an existing behavior pack with an `@minecraft/server` dependency. Import its named export from a script module.
3. Call the effect in a writable server tick with two valid, loaded entities in one dimension.

~~~js
import { cast } from "./coil_arc.js";

export function discharge(source, target) {
  return cast(source, target);
}
~~~

The return value cancels scheduled updates. The coil module includes no target selection, damage or collision logic. Inputs beyond 64 blocks are ignored. This is a helper limit. Ground effects use entity locations, other effects use head positions. The preview uses a synthetic path. Server tick rate and client rendering can change timing in game.

### Adaptive Chain · mcfx:grapple

Import `cast` from `./grapple.js` and call `cast(source, target, { speed: 5.2, returnSpeed: 4, hold: 18, range: 12 })`. The chain launches at 5.2 blocks per second, holds for 18 ticks and retracts at 4 blocks per second. Its default range is 12 blocks. The target can be an entity or a world position. The tip stops at the first intercepted entity or block, follows a hit entity during the hold and then retracts. The module applies no damage or pulling force. To draw only a continuous chain, call `fitChain(dimension, start, end)` each tick.

The leading link stays locked to the tip. Each link spans 12 pixels at 16 pixels per block. Only the source end is cropped, rounding into the emitter by less than one pixel. Update the script and particle JSON together so both faces use the same crop. The viewer simulates a successful latch over the nominal distance. Only the server script tests obstacles and actual travel distance.

### Twin Shackle · mcfx:twin_shackle

Install the **All effects** ZIP in the resource pack and download **Script API** into the behavior pack. Call `cast(source, target)` once within 32 blocks. At contact one emitter triggers `mcfx:chain_bind` at the target’s feet. Both arms stay attached to the impact location throughout the 3.2-second bind and then retract together. The preview holds the target marker in place. The script provides visuals only, so a game that needs immobilization must enforce that separately.

For a new recipe, declare a supported `TECHNIQUE` key in the Python module and consume the variables emitted by the corresponding driver in [rig.js](../web/rig.js). Use null-coalescing defaults to preserve command playback on optional variants. The viewer and downloaded module share the same driver. View-only markers and preset values are excluded from resource pack exports.
