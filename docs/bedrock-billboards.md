# Billboard checks on Windows Bedrock 1.26.71

The audit at e6bc96f found 47 of 138 recipes reading variables assigned by
particle update expressions in billboard calculations. This counts exposure,
not confirmed failures. The other 91 recipes retain the same exported JSON.

## Observations

Bedrock MCP captured separate casts in isolated worlds against black concrete.
The emitter was at the feet. The player camera was fixed at (0, 1.68, 0)
looking along +Z. The oblique camera at (2, 2.5, 3) and the high camera at
(1, 4, 1) looked at (0, 0.9, 0), all relative to the emitter. Capture latency
was roughly a quarter second. Frames are representative samples. A pack load
warning appeared during world entry. The original and control identifiers
were tested together in a fresh world with the same textures. Blank captures
from an inactive add-on were discarded.

| Effects | Observations |
| --- | --- |
| claw_rend, cross_fang, axe_cleave, rune_bolt | The original captures showed fragments or late sparks. Evaluating the billboard expressions independently restored the main strokes or bolt. Changing only one of size, UV or direction did not restore the claw in the samples. |
| storm_lock | All panels could lie flat. Calculating direction independently restored the sides. |
| crystal_relay_cube | Independent calculations restored the sides. Reversing the cap direction restored the tops. Two clear rows on each side of each tile removed stray lines in the pulse. A pedestal side was missing on one cast at 40 births/s. The final 60 births/s version was sampled from the front, oblique, high and a second oblique view. |
| chain_bind | The existing wrap was visible in the oblique view. Its JSON was unchanged. |
| dragon_breath, gale_cut | The flame and slash were visible at eye height. The slash crosses the view quickly, so the second capture started later. |
| basalt_rift, build_stamp, hammer_quake, healing_field, magma_strike, spike_trap | The caps and ground details were visible from above after correcting the vertical normals. |

## Reproduction and limits

Use the [skill workflow](../skills/minecraft-particle/SKILL.md) to export both
the texture and JSON. For a direction control use one 1.1-block square at
(0, 1, 0), a fixed opaque sprite and a custom direction_z normal (0, Y, Z).
With the high camera and Z = 0, Y = -1 was visible and Y = 1 was hidden.
At Z = 0.1, 0.7 and 1.5, Y = 1 was visible and Y = -1 was hidden. The viewer
reverses Y only for exactly axial normals. The transition threshold near
zero was not measured.

The viewer models the last update of an emitter as visible at draw time.
This reproduces the observed failures. Internal client scheduling is unknown.
The exporter avoids relying on that ordering by computing each affected
scalar with expression-local temporaries. Position and rotation still use the
update formulas. The parity check compares authored Python simulation values
with compiled JavaScript output, including direction, for 60 fixed steps.
It does not certify every frame, other clients or the remaining 123 effects
in game. Indexed faces can still skip a slot during a long frame.
