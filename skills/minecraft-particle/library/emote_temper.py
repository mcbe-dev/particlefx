"""A red four-pronged anger mark rattles twice."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.1, 'height': 3.35, 'body': True, 'floor': 2.22, 'every': 1.52}
SECONDS = 3.04

COLORS = {'k': '481c31', 's': 'b92d38', 'm': 'f34439', 'd': 'ff8652', 'w': 'ffe0a4'}


def texture():
    mark = sprite("""
..............
...kk....kk...
...kwk..kdk...
...kdm..mmk...
.kkdmk..kmmkk.
.ddmk....kmmd.
.kk........kk.
.kk........kk.
.ddmk....kmmd.
.kkdmk..kmmkk.
...kdm..mmk...
...kdk..kmk...
...kk....kk...
..............
""".split(), COLORS)
    accent = {}
    frames = []
    for stage in range(7):
        frame = {}
        for (x,y), color in mark.items():
            if stage == 0 and abs(x-6)+abs(y-6)>2:
                continue
            if stage == 1 and abs(x-6)+abs(y-6)>5:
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
            "identifier": "mcfx:emote_temper",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/emote_temper"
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
                "max_lifetime": 1.14
            },
            "minecraft:particle_initialization": {
                "per_update_expression": UPDATE
            },
            "minecraft:particle_motion_parametric": {
                "relative_position": ["-0.32+0.022*Math.sin(3240*v.t)*(1-v.u)", "-0.35+0.05*v.hop+0.012*Math.sin(360*v.u)", 0.29],
                "rotation": "9*Math.sin(1800*v.t)*(1-v.u)"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    0.21875,
                    0.21875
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
