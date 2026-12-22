"""Builder for particles that use the CC0 sprites from Snowstorm. See sprites/snowstorm/SOURCE.md."""
from pathlib import Path

from PIL import Image

SPRITES = Path(__file__).resolve().parent.parent / "sprites" / "snowstorm"
CREDIT = {
    "text": "Sprite by JannisX11, from Snowstorm (CC0 1.0)",
    "url": "https://github.com/JannisX11/snowstorm/tree/a28b9a2b0b961514bc4a54fcceb75519ebdc5bd5/assets",
}


def load(name):
    with Image.open(SPRITES / f"{name}.png") as image:
        return image.convert("RGBA")


def particle(name, size, uv, components):
    width, height = load(name).size
    return {
        "format_version": "1.10.0",
        "particle_effect": {
            "description": {
                "identifier": f"mcfx:snowstorm_{name}",
                "basic_render_parameters": {
                    "material": "particles_alpha", "texture": f"textures/particle/mcfx/snowstorm_{name}"},
            },
            "components": {
                **{f"minecraft:{key}": value for key, value in components.items()},
                "minecraft:particle_appearance_billboard": {
                    "size": [size, size],
                    "facing_camera_mode": "lookat_xyz",
                    "uv": {"texture_width": width, "texture_height": height, **uv},
                },
            },
        },
    }
