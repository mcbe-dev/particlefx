# Chain rendering on Bedrock 1.26.71.1

The Windows client reported an invalid direction mode for a test chain using
`"mode": "custom_direction"`. Use `"mode": "custom"` with a three-component
`custom_direction` vector. [Snowstorm](https://github.com/JannisX11/snowstorm/blob/a28b9a2b0b961514bc4a54fcceb75519ebdc5bd5/src/input_structure.js#L447-L449)
also uses this spelling. Its renderer [Wintersky](https://github.com/JannisX11/Wintersky/blob/2ddcb7da1b5e6959d96d1b994446e31570281730/src/emitter.js#L286-L290)
was a reference for orientation.

## What the controls showed

* A single rotating link disappeared when its normal pointed away. The 3D
  preview tests each link against the vector from its center to the camera.
  Front-view thumbnails use a parallel viewing direction.
* For the geometry control, 34 individually indexed links formed a helix of
  radius 0.56 blocks with a rise of 0.031 blocks per link. The initial phase,
  radius and link positions were fixed. This removed birth timing as a variable.
* The timing control used 30 particles per second for 1.15 s, capped at 34.
  We set lifetime to `5 - variable.emitter_age` and placed a second emitter's
  markers at X = `3 * (5 - variable.particle_lifetime) - 1.72`, with random Y.
  Two particles born in the same update can have identical X. In one run,
  34 markers occupied 31 link indices. The regression test uses the first
  nine distinct timestamps of this run.

## Comparison

Bedrock MCP captured a 1920 × 1057 view. We used an 800 × 800 center crop,
matched the camera projection (2.3 blocks away, target height 0.83, focal
length 915.39 pixels) and used a dark backdrop with no player. For each
image we counted a pixel as foreground if its largest RGB channel exceeded
43. The scores are intersection over union of the two foreground masks.

| Control | Views | Two-sided, fixed 30 Hz | One-sided, matched timing |
| --- | --- | --- | --- |
| Fixed geometry | Front, 22° and 64° elevation | 44.3–52.0% | 92.1–93.8% |
| Three timing runs | 22° and 64° per run | 40.0–51.8% | 91.7–92.7% |

The timing comparison replayed the observed emission times. The web preview uses
60 Hz simulation steps for steady emitters with directed billboards
(`direction_z`), including warm-up and GIF export. This keeps slow browser
frames from skipping faces. Other steady emitters use browser frame intervals
and GIF export samples recent intervals when available. A different frame rate or random seed can
change which links coincide. Fixed-step Python parity checks simulation
values only. They do not validate camera facing, lighting or GPU output.
