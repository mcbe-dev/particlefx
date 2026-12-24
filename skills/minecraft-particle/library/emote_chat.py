"""A speech balloon bobs over a talkative character."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.1, 'height': 3.35, 'body': True, 'floor': 2.22, 'every': 2.24}
SECONDS = 4.48

COLORS = {'k': '26304a', 's': '546680', 'm': '96a9c2', 'd': 'd9e6ef', 'w': 'ffffff'}


def texture():
    mark = sprite("""
..............
..............
..kkkkkkkkkk..
.kwwwwwwwwwwk.
.kwwwwwwwwwwk.
.kwkkwkkwkkwk.
.kwkkwkkwkkwk.
.kddddddddddk.
..kkkddkkkkk..
...kddk.......
...kdk........
...kk.........
..............
..............
""".split(), COLORS)
    accent = {}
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
        if stage in (2,4):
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
            "identifier": "mcfx:emote_chat",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/emote_chat"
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
                "max_lifetime": 1.86
            },
            "minecraft:particle_initialization": {
                "per_update_expression": UPDATE
            },
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    0,
                    "0.037*Math.sin(540*v.u)",
                    0
                ],
                "rotation": 0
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
