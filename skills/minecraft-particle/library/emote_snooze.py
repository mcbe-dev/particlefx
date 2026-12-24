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
    accent = sprite("""
..............
..............
..............
..............
..............
..............
..............
..............
kkkkkk........
kwwddk........
kkkdmk........
.kdmkk........
kmmmdk........
kkkkkk........
""".split(), COLORS)
    frames = []
    for stage in range(7):
        frame = {}
        for (x,y), color in mark.items():
            if stage == 0 and y < 8:
                continue
            if stage == 1 and y < 5:
                continue
            if stage == 5 and (x+2*y)%4 == 0:
                continue
            if stage == 6 and (x*3+y)%5 != 0:
                continue
            frame[x,y] = color
        if stage in (2, 3, 4):
            frame.update(accent)
        frames.append(frame)
    return strip(frames, 14, 14)


UPDATE = (
    "v.t=v.particle_age;"
    "v.u=v.t/v.particle_lifetime;"
    "v.p=Math.clamp(v.t/0.19,0,1);"
    "v.hop=Math.sin(180*v.p);"
    "v.end=v.particle_lifetime-v.t;"
    "v.frame=v.end<0.055?6:(v.end<0.115?5:(v.t<0.045?0:(v.t<0.095?1:(v.t<0.29?2:(v.t>0.48&&v.t<0.65?4:3)))));"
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
                    0.4375,
                    0.4375
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 98,
                    "uv": [
                        0,
                        "14*(v.frame)"
                    ],
                    "uv_size": [
                        14,
                        14
                    ]
                }
            }
        }
    }
}
