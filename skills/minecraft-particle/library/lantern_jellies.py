"""해파리 야광 · 투명한 갓이 오므라들 때마다 해파리가 조금씩 떠오르고 다리 끝의 푸른 빛이 사라집니다."""
from pixels import sprite, strip

TAGS = ['glow', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.88}
SECONDS = 7.76
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff', 'g': 'c0aaf0', 'x': '966be7'}
TILES = [
    (2, 3, """
.fee.
egcd
dggb
"""),
    (1, 1, """
..fee..
.ecbcd.
dgggggd
bddbddb
.g.g.g.
.x.g.x.
..x.x..
"""),
    (1, 2, """
..fff..
.ebecd.
.dgggd.
..ccc..
..g.g..
.x.g.x.
"""),
    (2, 2, """
.effe.
egebge
bddcdb
.gggg.
.x..x.
"""),
    (2, 3, """
e....e
.d..g.
..x...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=3.76-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.23*v.j);"
    "v.d=2.35+.21*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=1.14*Math.cos(v.a)+.21*Math.sin(310*v.u+v.a);"
    "v.y=.26+1.89*v.u-.083*Math.sin(1080*v.u);"
    "v.z=.81*Math.sin(v.a)+.29*v.s;"
    "v.turn=0;"
    "v.frame=v.u<.07?0:(v.u<.89?(1+Math.mod(Math.floor(v.u*12),3)):4);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.85+.32*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lantern_jellies",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/lantern_jellies"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.273
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "3.76-v.emitter_age"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 50,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            }
        }
    }
}
