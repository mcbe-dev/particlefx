"""무지개 거품 · 바닥에서 피어오른 비눗방울이 높이를 달리해 터지며 짧은 빛을 남깁니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.01}
SECONDS = 6.02
COLORS = {'k': '324979', 'a': '49629e', 'b': '6287c0', 'c': '74b3de', 'd': '77eee6', 'e': 'a5fff6', 'f': 'ffffff', 'g': 'd395f7', 'x': 'f9bae7'}
TILES = [
    (5, 5, """
.e.
c.b
.g.
"""),
    (4, 4, """
..dec.
.f...b
e....b
b....g
.c..g.
..gx..
"""),
    (2, 2, """
...edcc..
..f....b.
.ef.....b
df......b
c.......b
b.......g
.g.....x.
..gx..x..
...gxx...
"""),
    (2, 2, """
...dede..
..f....b.
.ef.....c
ed......b
c.......b
b.......g
.g.....g.
..gx..x..
...gxx...
"""),
    (1, 2, """
.....e.....
..e....c...
...f.....b.
d..........
.........g.
...........
.g.........
........x..
....g.x....
"""),
    (1, 4, """
.....f.....
....efe....
.....f.....
...........
...........
..g......e.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.birth=2.87-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,19);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.11+.057*v.j);"
    "v.d=1.05+.48*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.rad=Math.mod(v.j*5,13)/12;"
    "v.r=(.54+1.18*v.rad)*(.62+.38*v.e);"
    "v.x=v.r*Math.cos(v.a)+.16*Math.sin(320*v.u+v.a);"
    "v.y=.12+(.66+.49*v.q+.36*v.rad)*v.u;"
    "v.z=v.r*Math.sin(v.a)+.14*v.s;"
    "v.turn=0;"
    "v.frame=v.u<.08?0:(v.u<.17?1:(v.u<.69?2:(v.u<.81?3:(v.u<.89?4:5))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.43+.48*Math.mod(v.j*3,7)/6):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:foam_fizz",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/foam_fizz"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.023
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 60
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.87-v.emitter_age"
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
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 84,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
                    ]
                }
            }
        }
    }
}
