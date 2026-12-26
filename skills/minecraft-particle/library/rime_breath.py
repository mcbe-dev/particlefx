"""서리 숨결 · 입 앞에서 뿜은 냉기가 전방으로 넓어지며 안개 끝에 눈 결정이 맺힙니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'trail']
PREVIEW = {'width': 6.55, 'height': 3.85, 'focus_z': 2.11, 'body': True, 'floor': 0, 'every': 2.36}
SECONDS = 4.72
COLORS = {'k': '324f83', 'a': '4476a6', 'b': '5791c9', 'c': '68b5e6', 'd': '91d8fc', 'e': 'c6f1ff', 'f': 'f4ffff'}
TILES = [
    (4, 5, """
..de..
.eddd.
ddccb.
.cbc..
"""),
    (2, 3, """
...eee...
..eeede..
.defeddec
dedeeeddc
ceeddcccb
.dccbcc..
..bbc....
"""),
    (1, 2, """
....ee.ee...
..eeddedde..
.deeefeeeed.
.deee..cdd..
deed..dd..dc
ced..d...cbc
.ddcc.ddccb.
..cccbb.b...
...b....b...
"""),
    (1, 3, """
....e...e..
..dd.e...d.
.de...f..e.
dc..ede...c
.b....d...c
..cc....bc.
...b.......
"""),
    (2, 2, """
....e....
..d.f.d..
.d.eee.d.
..efefe..
.efffffe.
..efefe..
.d.eee.d.
..d.f.d..
....e....
"""),
    (2, 2, """
....e....
.d..f..d.
...eee...
...efe...
.efffffe.
...efe...
...eee...
.d..f..d.
....e....
"""),
    (3, 4, """
...e....
.d...e..
...f....
........
.c...d..
"""),
    (3, 6, """
..e....
.....c.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.birth=2.22-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,20);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.092+.052*v.j);"
    "v.d=.84+.18*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=(.17+1.42*v.u)*Math.sin(v.a);"
    "v.y=1.18-.55*v.u+(.15+.23*v.u)*Math.cos(v.a);"
    "v.z=.86+v.u*(2.87+v.q);"
    "v.turn=v.hand*(17+v.u*63);"
    "v.frame=v.u<.12?0:(v.u<.27?1:(v.u<.49?2:(v.u<.60?3:(v.u<.84?(Math.mod(v.j,3)==0?4:5):(v.u<.93?6:7)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.39+.77*v.u):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rime_breath",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rime_breath"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 63
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.22-v.emitter_age"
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
                    "texture_height": 112,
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
