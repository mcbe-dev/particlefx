# particlefx

Minecraft Bedrock particles made in code, with a Claude Code skill to make your own.

![Every particle in the library](docs/gallery.gif)

Each particle is one Python file that makes its pixel texture and holds its particle JSON. The first eight were tuned against vanilla particles until size, color, timing and motion matched. Ten more are built from those. The `effect_*` particles cover 38 status effects, some of them in two versions, and the `simple_*` ones are small, plain takes on 13 effects with other motifs. The four named `snowstorm_*` use CC0 sprites by JannisX11 from [Snowstorm](https://github.com/JannisX11/snowstorm), with motion made here.

The images here come from the offline preview. [Chain tests on Bedrock for Windows](docs/chain-rendering.md) cover directed billboards and steady emission. The full library has not been tested in game.

## Playground

**[Open the playground](https://mcbe-dev.github.io/particlefx/)**. It plays every particle live in 3D, lets you turn the view and change size, amount, lifetime, motion and colors, and gives you the changed JSON, the texture and PNG or GIF exports of the view. Every push to `main` publishes it. To build it into `dist/index.html` yourself and check that it matches the Python preview:

```
python web/build.py
node --test web/renderer.test.js
python web/parity.py
```

Choose **Free** to drag the camera, **Orbit** to circle the effect, or **3-view** to watch synchronized front, diagonal and overhead views. Press **3-view** again to switch between a single row and one view above two. The layout stays selected on resize. Copy the URL to share Motion, Colors and View settings. Adjustments replace the current history entry. Pause freezes the camera and particles together. Dragging during Orbit switches to Free. Reset restores the initial camera.

Right-click or long-press the canvas to access file actions. You can also focus it and press **Shift+F10**. The same PNG and GIF controls are available under **Files → Preview**. PNG captures the current frame and GIF starts at that frame. Orbit records one full turn from the selected angle. Three-view exports use the selected layout. Use **Files → texture** for the resource pack sprite sheet.

## Use a particle

You need Python 3.10 or newer and Pillow (`pip install pillow`).

```
git clone https://github.com/mcbe-dev/particlefx
cd particlefx
python skills/minecraft-particle/tools/fx.py list
python skills/minecraft-particle/tools/fx.py export frost_nova healing --out path/to/resource_pack
```

This writes `particles/<name>.json` and `textures/particle/mcfx/<name>.png` into the resource pack. In game, run:

```
/particle mcfx:frost_nova ~ ~1 ~
```

`crit`, `soul` and `spell` read variables such as `variable.direction` or `variable.color`, so spawn them from a script or server that sets those.

## Make your own with Claude Code

Copy `skills/minecraft-particle` into `~/.claude/skills/`, then ask for what you want: "a blue soul flame", "falling autumn leaves", "a poison cloud". The skill picks the closest recipes, writes a new one, renders it, looks at the result and refines it.

| Command | What it does |
|---|---|
| `fx.py list` | Lists the library |
| `fx.py render <recipe>` | Writes a contact sheet and a GIF |
| `fx.py check <recipe>` | Finds broken UVs, expressions and materials |
| `fx.py export <recipe>` | Writes resource pack files |
| `fx.py accept <recipe>` | Adds an approved recipe to the library |
| `fx.py gallery` | Animates the whole library in one GIF |
| `compare.py <recipe>` | Measures a recipe against a vanilla particle |

Keep drafts in `candidates/` until they are approved. [SKILL.md](skills/minecraft-particle/SKILL.md) has the full workflow and [style.md](skills/minecraft-particle/docs/style.md) has the measured vanilla style.

## Credits

- [pixelfx](https://github.com/patch-gg/pixelfx) for the draft, render, look, refine method.
- [Wintersky](https://github.com/JannisX11/wintersky) for the particle behavior the preview follows.
- [Snowstorm](https://github.com/JannisX11/snowstorm) by JannisX11 for the ball, dirt, leaves and magic sprites, released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The files are unmodified and their motion is made here. [SOURCE.md](skills/minecraft-particle/sprites/snowstorm/SOURCE.md) has the exact files and the license statement.
- [Mojang/bedrock-samples](https://github.com/Mojang/bedrock-samples) as the measuring stick. No Mojang files are included here.

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.

## License

[MIT](LICENSE), except the sprites in `skills/minecraft-particle/sprites/snowstorm/`, which are CC0 1.0.
