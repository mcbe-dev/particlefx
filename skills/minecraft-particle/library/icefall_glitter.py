"""빙하 가루비 · 차가운 공기 속에 가늘고 긴 얼음 결정이 생겨납니다. 기울어지는 순간마다 한 면만 빛나며 천천히 내려옵니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.47}
SECONDS = 6.94
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (1, 2, """
.b.
.c.
"""),
    (1, 1, """
.e.
.fc
.d.
"""),
    (1, 1, """
.d.
dec
.c.
"""),
    (1, 2, """
.b.
.d.
"""),
    (1, 2, """
d..
..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.87*v.particle_random_2);"
    "v.d=1.78+.51*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=1.26*Math.cos(v.a)+.38*v.u+.09*Math.sin(419*v.u+v.a);"
    "v.y=.17+(1.58+.74*v.q)*(1-v.u);"
    "v.z=.96*Math.sin(v.a)+.127*v.u;"
    "v.turn=v.a+213*v.u;"
    "v.frame=v.u<.11?0:(v.u>.88?4:(Math.cos(1180*v.u+v.a)>.78?1:(Math.cos(1180*v.u+v.a)>.11?2:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.65+.26*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:icefall_glitter",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/icefall_glitter"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 3.35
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 30,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
