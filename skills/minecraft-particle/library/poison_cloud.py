"""Drifting green puffs that swell, open up and break into a few pixels: poison areas, swamp gas. Based on smoke."""
from pixels import rgb, strip

PREVIEW = {"every": 2.4, "width": 3.0, "height": 2.4, "floor": 0.1}
SECONDS = 4.8
TONES = {"l": "b9dc62", "m": "8dbb42", "d": "648f33"}
FRAMES = [["........", "........", "...ll...", "..llm...", "..mmmd..", "...dd...", "........", "........"],
          ["........", "..lll...", ".llmmll.", ".lmmmlm.", ".mmmmmmd", "..mddmd.", "...dd...", "........"],
          ["..lll...", ".lllmll.", "llmmmllm", "lmmmmmmm", "mmmmmmdd", ".mmddmd.", "..ddmd..", "........"],
          ["..ll.l..", ".llmmll.", "llmmmlm.", "lmmmm.md", "mm.mmddd", ".mdddmd.", "..d.d...", "........"],
          ["..ll.l..", ".lm..ll.", "lmm..mmm", "mm....md", ".mm.m.dd", ".md..dd.", "..d.d...", "........"],
          [".l...l..", "lm....l.", "......m.", "m......d", ".m....d.", "........", "..d..d..", "........"],
          ["......l.", ".l......", "........", ".......m", "m.......", "........", "...d....", "........"]]


def texture():
    return strip([{(x, y): rgb(TONES[key], 175) for y, row in enumerate(rows) for x, key in enumerate(row) if key != "."}
                  for rows in FRAMES], 8, 8)


SIZE = "0.2 + variable.particle_random_1 * 0.12"
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:poison_cloud",
            "basic_render_parameters": {"material": "particles_blend", "texture": "textures/particle/mcfx/poison_cloud"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 1.6},
            "minecraft:emitter_rate_steady": {"spawn_rate": 9, "max_particles": 30},
            "minecraft:emitter_shape_box": {
                "half_dimensions": [0.8, 0.3, 0.8], "offset": [0, 0.45, 0], "direction": "outwards"},
            "minecraft:particle_initial_speed": "Math.random(0.1, 0.35)",
            "minecraft:particle_lifetime_expression": {"max_lifetime": "Math.random(1, 1.8)"},
            "minecraft:particle_motion_dynamic": {"linear_acceleration": [0, 0.35, 0], "linear_drag_coefficient": 0.8},
            "minecraft:particle_appearance_billboard": {
                "size": [SIZE, SIZE],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8, "texture_height": 56,
                    "flipbook": {"base_UV": [0, 0], "size_UV": [8, 8], "step_UV": [0, 8],
                                 "max_frame": 7, "stretch_to_lifetime": True},
                },
            },
            "minecraft:particle_appearance_lighting": {},
        },
    },
}
