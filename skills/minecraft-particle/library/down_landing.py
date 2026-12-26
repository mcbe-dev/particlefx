"""깃털 낙법 · 착지한 발 주변에서 흰 깃털이 부채처럼 퍼지고 천천히 흔들리며 내려앉습니다."""
from pixels import sprite, strip

TAGS = ['drift', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.1}
SECONDS = 4.2
COLORS = {'k': '425170', 'a': '63749a', 'b': '849bb3', 'c': 'a3becf', 'd': 'c7d9df', 'e': 'e9ece4', 'f': 'fffdf3'}
TILES = [
    (4, 4, """
.ed.
dcb.
.b..
"""),
    (3, 3, """
...e.
..fe.
.fdd.
dec..
bc...
a....
"""),
    (2, 1, """
.....ff
....fef
...efed
.fe.fdc
.defec.
.efb.d.
.dc.c..
cb.....
a......
"""),
    (3, 2, """
....e.
...fe.
..efd.
.ede..
.fd...
.c....
b.....
"""),
    (3, 3, """
...e..
...d..
.ec...
.c....
b.....
"""),
    (4, 5, """
..e.
...c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=1.96-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.081+.051*v.j);"
    "v.d=1.07+.19*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.r=.17+(.69+.47*Math.mod(v.j*3,7)/6)*v.e;"
    "v.x=v.r*Math.cos(v.a)+.13*Math.sin(385*v.u+v.a)*v.u;"
    "v.y=.13+(.41+.54*v.q)*v.s*(1.35-.88*v.u);"
    "v.z=v.r*Math.sin(v.a);"
    "v.turn=v.a+89*v.u+30*Math.cos(v.a+455*v.u);"
    "v.frame=v.u<.07?0:(v.u<.17?1:(v.u<.76?(Math.cos(535*v.u+v.a)>0?2:3):(v.u<.91?4:5)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.71+.18*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:down_landing",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/down_landing"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.96-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 72,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
