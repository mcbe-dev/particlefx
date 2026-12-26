"""망토 빗물 털기 · 등 뒤 망토에 고였던 빗물이 양옆으로 확 털리며 부채꼴로 퍼져 땅에 흩어집니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.93}
SECONDS = 3.86
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 3, """
.de.
.cb.
"""),
    (1, 3, """
.ecd.
cbba.
"""),
    (2, 2, """
.e.
.d.
.c.
"""),
    (2, 3, """
.ef.
dcbb
"""),
    (1, 3, """
e..c.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.13+.29*v.particle_random_3);"
    "v.d=1.04+.22*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.arc=4*v.u*(1-v.u);"
    "v.x=(v.particle_random_2>.5?1:-1)*(.269+(.29+.64*v.q)*v.e);"
    "v.y=.079+(.76+.4*v.particle_random_4)*(1-v.u*v.u)+.34*v.arc;"
    "v.z=-.19-(.27+.67*v.r)*v.u;"
    "v.turn=(v.particle_random_2>.5?1:-1)*(59-99*v.u);"
    "v.frame=(v.u<0.11?0:(v.u<0.23?1:(v.u<0.55?2:(v.u<0.87?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.67+.22*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cloak_runoff",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cloak_runoff"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 14
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.81
            },
            "minecraft:particle_initialization": {
                "per_update_expression": UPDATE
            },
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    "v.z*Math.cos(v.h)-v.x*Math.sin(v.h)",
                    "v.y",
                    "v.z*Math.sin(v.h)+v.x*Math.cos(v.h)"
                ],
                "rotation": "v.turn"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "0.25*v.size",
                    "0.25*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 40,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
