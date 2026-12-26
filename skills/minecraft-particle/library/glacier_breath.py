"""빙하의 숨구멍 · 땅에서 올라온 작은 기포 안에 서리가 끼고 여섯 갈래의 얼음 결정으로 바뀝니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.68}
SECONDS = 5.36
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (3, 3, """
.de.
e..b
.cc.
"""),
    (2, 2, """
.eed.
ed..c
d...b
c..db
.cbb.
"""),
    (2, 2, """
.eed.
edf.c
d.f.b
cdffd
.cbb.
"""),
    (2, 2, """
..f..
cdfdc
..f..
cdfdc
..e..
"""),
    (1, 1, """
...f...
d..f..d
.edfde.
...f...
.ddfdd.
e..d..e
...d...
"""),
    (1, 2, """
d..e..d
.......
..dd...
......e
d......
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.56-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.092*v.j);"
    "v.d=1.37+.18*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(.31+.49*v.r)*Math.cos(v.a);"
    "v.y=.12+1.29*Math.min(.78,v.u)+.09*v.s;"
    "v.z=(.31+.49*v.r)*Math.sin(v.a);"
    "v.turn=19*v.hand*v.u;"
    "v.frame=(v.u<0.09?0:(v.u<0.41?1:(v.u<0.51?2:(v.u<0.62?3:(v.u<0.87?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.72+.34*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:glacier_breath",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/glacier_breath"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.56-v.emitter_age"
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
                    "texture_height": 60,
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
