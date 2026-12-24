# Techniques and reference models

Use **Info** to inspect an effect, then **Preview with 2 points** to exercise its coordinate inputs. Search for `script api` to find all compatible recipes, or for a technique such as `Pixel Tiling` or `Event Chain`. The names are catalog metadata. The Bedrock JSON only contains the components and variables needed at runtime.

## Model behavior

- **None** and **Player** retain the authored animation on existing effects. The three script-only examples use fixed endpoints or fire forward from the player.
- **1 point** moves the orange target while the source stays fixed. **2 points** also moves the blue source. Distance sets the nominal span in blocks. Live endpoints can move closer together or farther apart.
- Ordinary effects play at each moving locator. This visual comparison does not add targeting to the downloaded JSON.
- A snapshot samples the markers at cast time. Later movement can separate the effect from the markers. Live effects resample during playback. To compare the two, try Target Cast and Target Seek.
- The top-left camera in 4-view follows the source in linked point mode. Pause, speed, PNG and GIF use the same simulation. Shared links store `model=none|player|one|two` and `span`. Legacy `body=true|false` links still work.

## Catalog review

The existing library has 168 recipes including the internal Verdant Return layer. The following 16 accept optional coordinate input. The rest retain local coordinates because they depict single-location cues, fixed weapon geometry, formations or event layers. Their existing rendering techniques are derived from the compiled components.

| Technique | Existing recipes | Behavior |
|---|---|---|
| Tiled Discharge | coil_arc | Two snaps across a moving gap, refreshed every two ticks, six blocks per strip |
| Tiled Chain | arc_chain | Two tiled legs and a central bend on a horizontal plane |
| Live Transfer | life_siphon | Moving stream and receiving heart sampled every two ticks |
| Endpoint Relay | crystal_relay, crystal_relay_cube | Sampled crystal positions, unchanged local geometry |
| Snapshot Aim | rune_bolt, sonic_pulse, triple_shot | Aimed trajectory with authored burst, rings or arrow spread |
| Ground Path | venom_lob, ember_rush, dusk_chakram | Sampled landing, dash or return path |
| Step Spacing | spirit_tracks | Alternating tracks at roughly 0.43-block intervals |
| Range Crop | zenith_lance, zenith_trident, magma_fault | Preserves pixel density up to 10, 10 and 4.25 blocks respectively |
| Radial Crop | vigil_cross | Symmetrical crop about the midpoint, up to eight blocks |

The three drafts use **Snapshot Aim** (target_cast), **Live Pursuit** (target_seek) and **Live Tether** (electrode_link). The latter two update every tick and every two ticks respectively. **Pixel Tiling** identifies repeating discharges. **Range Crop** and **Radial Crop** keep unique illustration details within the source texture.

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

The return value cancels scheduled updates. The module includes no target selection, damage or collision logic. Inputs beyond 64 blocks are ignored. This is a helper limit. Ground effects use entity locations, other effects use head positions. The preview uses a synthetic path. Server tick rate and client rendering can change timing in game.

For a new recipe, declare a supported `TECHNIQUE` key in the Python module and consume the variables emitted by the corresponding driver in [rig.js](../web/rig.js). Use null-coalescing defaults to preserve command playback on optional variants. The viewer and downloaded module share the same driver. View-only markers and preset values are excluded from resource pack exports.
