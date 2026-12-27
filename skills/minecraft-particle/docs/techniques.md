# Particle techniques

These excerpts use variables from the linked sources. Open each complete recipe for its inputs, texture and timing.
Run `python skills/minecraft-particle/tools/fx.py techniques --json` for the same examples as structured data.

## Draw both sides of a sweep

[Open gale_cut](https://mcbe-dev.github.io/particlefx/#gale-cut) · [Recipe](../library/gale_cut.py)

![diagonal view of gale_cut across four samples](techniques/sweep.png)

Pack the front and back of each animation frame into adjacent tiles. Both faces read the same cast clock. Later particles use separate spark tiles.

~~~molang
v.tick = Math.clamp(Math.floor(v.t * 30), 0, 15);
v.tile = v.blade ? v.tick * 2 + v.back : (v.age < 0.09 ? 32 : 33);
~~~

Change the 30 fps tile clock to alter the sweep speed. Keep the last frame index, paired tile count and spark offsets consistent.

A missing reverse tile makes the slash disappear from behind. Compare the first-person and diagonal views and turn the emitter by 90 degrees.

## Anchor a ground mark and lift the details

[Open healing_field](https://mcbe-dev.github.io/particlefx/#healing-field) · [Recipe](../library/healing_field.py)

![top view of healing_field across four samples](techniques/floor.png)

Reserve the first births for the floor. Hold the base just above the ground while independent sprouts and motes rise from the perimeter.

~~~molang
v.floor = v.birth <= 0.0501;
v.y = v.floor ? 0.025 : 0.09 + (1.15 + v.particle_random_4) * v.u;
~~~

Adjust the 0.025 block clearance separately from the rise height. The floor uses the downward custom normal [0, -1, 0].

Inspect a shallow angle for flicker. Make sure the center symbol stays readable underneath the rising sprites.

## Send a wave along a path

[Open ember_rush](https://mcbe-dev.github.io/particlefx/#ember-rush) · [Recipe](../library/ember_rush.py)

![diagonal view of ember_rush across four samples](techniques/wave.png)

Share one random value between distance and start delay. Farther sprites begin later, so a group of short flames reads as a moving front.

~~~molang
v.dist = (v.linked??0)?v.particle_random_1*v.distance:1.65+v.particle_random_1*3;
v.age = v.particle_age - 0.43 * v.particle_random_1;
~~~

Increase 0.43 to slow the front. In the default cast 1.65 is the starting distance and 3 is the spread in blocks.

Hide sprites before their local start time. Independent random values for delay and distance scatter the wave.

## Build a rotating cube from faces

[Open crystal_relay_cube](https://mcbe-dev.github.io/particlefx/#crystal-relay-cube) · [Recipe](../library/crystal_relay_cube.py)

![diagonal view of crystal_relay_cube across four samples](techniques/solid.png)

Index opposite relay endpoints in pairs. Rotate the four side normals in 90 degree steps and give the top and bottom their own vertical normals.

~~~molang
v.face = Math.floor(v.i / 2) - (v.base ? 0 : 5);
v.turn = v.base ? 0 : 25 + v.t * (v.right ? -45 : 45);
v.a = v.face * 90 + v.turn;
~~~

The initial rotation is 25 degrees. The two ends turn at opposite rates of 45 degrees per second.

Keep cap rotation in step with the sides. Check for holes at an oblique angle and at a simulated 15 fps.

## Pin a moving cast at impact

[Open twin_shackle](https://mcbe-dev.github.io/particlefx/#twin-shackle) · [Recipe](../library/twin_shackle.py) · [Script driver](../../../web/rig.js)

![first view of twin_shackle across four samples](techniques/link.png)

Update the two arm tips in the driver. Emit one impact at the feet when the flight finishes. Chain Bind then runs at the captured location.

~~~javascript
const flightTicks = span => Math.max(5, Math.ceil(span * 20 / 7.5));
if (tick === flight - 1) emit(feet, { impact: 1 });
~~~

The driver uses 20 ticks per second, 7.5 blocks per second and at least five flight ticks. Match the hold to the child lifetime.

A moving target should stop pulling the impact after contact. Export the linked particles and the Script API module together.

## Leave lights on a moving path

[Open verdant_reap](https://mcbe-dev.github.io/particlefx/#verdant-reap) · [Recipe](../library/verdant_reap.py)

![diagonal view of verdant_reap across four samples](techniques/echo.png)

The parent changes position along the return path. Each timeline event launches a short-lived child emitter at the current particle position.

~~~python
effect["events"]={"light":{"particle_effect":{"effect":"mcfx:verdant_return","type":"emitter"}}}
effect["components"]["minecraft:particle_lifetime_events"]={
    "timeline":{f"{.94+i*.05:.2f}":"light" for i in range(13)}}
~~~

Move the first event from 0.94 seconds or change the 0.05 second interval. Keep the final event inside the parent lifetime.

Verify that the child stays at its event position. Include the child JSON and texture in the pack. Use the WebGL preview for events.

## Refresh the examples

Edit [techniques.json](../techniques.json). Run `python skills/minecraft-particle/tools/techniques.py --render` after [setting up WebGL capture](../../../README.md#capture-a-webgl-preview). Omit `--render` for text-only changes.
