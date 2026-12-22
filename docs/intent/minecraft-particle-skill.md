# Minecraft particle skill

## Goal

A skill that generates Minecraft Bedrock particles (texture and particle JSON) from a request in words, with results that look like they belong next to the vanilla ones.

## How the skill grows

1. Pick a vanilla particle from Mojang/bedrock-samples as the target.
2. Generate an original recipe in code, compare it with the target, and adjust until it is close.
3. The user judges the comparison. Only recipes the user passes enter the skill's library.
4. New particles are made from library recipes, so the skill gets better as the library grows.

The vanilla files are a measuring stick during calibration. They are not used when making a particle.

## Done

- A recipe passes the numeric limits in `compare.py` and the user approves how it looks.
- A request can be answered from library recipes without a copy of bedrock-samples.

## Out of scope

- Shipping Mojang textures or JSON, or copying their pixels.
- Java Edition particles.
- Sending particles from a server.
