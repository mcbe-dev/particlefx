"""A sleepy Z drifts up with a smaller echo."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.1, 'height': 3.35, 'body': True, 'floor': 2.22, 'every': 2.23}
SECONDS = 4.46

COLORS = {'k': '33224e', 's': '6141a1', 'm': '9968df', 'd': 'c8a5ff', 'w': 'fff4ff'}


def texture():
    mark = sprite("""
..............
..............
..............
......kkkkkkk.
......kwwdddk.
......kkkkdmk.
........kdmk..
.......kdmk...
......kdmkkk..
......kmmmmmk.
......kkkkkkk.
..............
..............
..............
""".split(), COLORS)
    small = sprite("""
kkkkkk
kwwddk
kkkdmk
.kdmkk
kmmmdk
kkkkkk
""".split(), COLORS)
    # Widen the billboard equally on both sides to preserve the large Z's pivot.
    # The small Z trails the sway by one pixel and rises on its own beat.
    frames = []
    for stage, offset in enumerate((None, None, None, (0, 9), (0, 8),
                                    (1, 8), (1, 9), (0, 9), None, None)):
        frame = {}
        for (x, y), color in mark.items():
            if stage == 0 and y < 8:
                continue
            if stage == 1 and y < 5:
                continue
            if stage == 8 and (x + 2*y) % 4 == 0:
                continue
            if stage == 9 and (x*3 + y) % 5 != 0:
                continue
            frame[x+3, y+1] = color
        if offset:
            dx, dy = offset
            frame.update({(x+dx, y+dy): color for (x, y), color in small.items()})
        frames.append(frame)
    return strip(frames, 20, 16)


UPDATE = (
    "v.t=v.particle_age;"
    "v.u=v.t/v.particle_lifetime;"
    "v.end=v.particle_lifetime-v.t;"
    "v.echo=v.t<0.16?2:(v.t<0.42?3:(v.t<0.81?4:(v.t<1.21?5:(v.t<1.57?6:7))));"
    "v.frame=v.end<0.055?9:(v.end<0.115?8:(v.t<0.045?0:(v.t<0.095?1:v.echo)));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:emote_snooze",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/emote_snooze"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.85
            },
            "minecraft:particle_initialization": {
                "per_update_expression": UPDATE
            },
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    "0.12*Math.sin(220*v.u)",
                    "0.07+0.25*v.u",
                    0
                ],
                "rotation": "12*Math.sin(310*v.u)"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    0.625,
                    0.5
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 20,
                    "texture_height": 160,
                    "uv": [
                        0,
                        "16*(v.frame)"
                    ],
                    "uv_size": [
                        20,
                        16
                    ]
                }
            }
        }
    }
}
