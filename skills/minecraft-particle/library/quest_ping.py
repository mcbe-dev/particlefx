"""A golden quest marker bobs over a mint chevron and bursts into flecks."""
from pixels import rgb, sprite, strip

PREVIEW = {"every": 1.6, "width": 1.55, "height": 1.55, "floor": 0.45}
SECONDS = 4.8


def texture():
    palette = {"w": "fffbd0", "l": "ffdc4b", "g": "ef9220", "d": "873f20",
               "a": "9ffff1", "b": "16ac9b"}
    mark = sprite([".llg.", "lwllg", "lwllg", ".llg.", ".llg.", ".lgd.", "..d..",
                   ".....", ".wlg.", ".lgd."], palette)
    arrow = sprite(["aa...aa", "baa.aab", ".baaab.", "..bbb.."], palette)
    frames = []
    for i, top in enumerate([5, 2, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1]):
        frame = {(x + 4, y + 12): c for (x, y), c in arrow.items() if i < 14}
        for (x, y), color in mark.items():
            if y + top < 12 and i > 0 and i < 13:
                frame[x + 5, y + top] = color
        if i in (2, 3, 4, 13, 14, 15):
            for side in (-1, 1):
                x = 7 + side * (i + 2 if i < 5 else i - 9)
                frame[x, 4] = rgb("ffeb78")
                if i in (3, 13):
                    frame[x, 3] = frame[x, 5] = frame[x + side, 4] = frame[x - side, 4] = rgb("fffbd0")
        frames.append(frame)
    return strip(frames, 16, 16)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:quest_ping",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/quest_ping"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.1},
            "minecraft:emitter_rate_instant": {"num_particles": 1},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_initial_speed": 0,
            "minecraft:particle_lifetime_expression": {"max_lifetime": 1.25},
            "minecraft:particle_appearance_billboard": {
                "size": [0.4, 0.4],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 16, "texture_height": 256,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [16, 16], "step_UV": [0, 16],
                                 "max_frame": 16, "stretch_to_lifetime": True},
                },
            },
        },
    },
}
