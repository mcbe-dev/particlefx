"""고사리 새순 · 돌돌 말려 있던 어린 고사리가 뻗어 오르며 양쪽 잎을 한 쌍씩 펼칩니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.17}
SECONDS = 6.34
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6'}
TILES = [
    (3, 6, """
.de.
.bd.
.ba.
"""),
    (2, 5, """
.ddc.
.ceb.
..ba.
..a..
"""),
    (2, 3, """
..edd.
.cd.c.
..cba.
cd.a..
..ba..
...a..
"""),
    (2, 1, """
...ee.
..dcdb
...cca
.c.bd.
..bcde
dc.b..
..aa..
...a..
"""),
    (1, 1, """
....ed..
...ed...
.e..b.cd
..dbdbc.
ed..b...
..cbccdc
....a...
....a...
"""),
    (1, 5, """
e...c...
..b...c.
.d..a...
...a....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=3.05-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.155*v.j);"
    "v.d=1.83+.14*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.79*Math.cos(v.a);"
    "v.y=.014+0.25*(.93+.37*v.q);"
    "v.z=.69*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.12?0:(v.u<0.24?1:(v.u<0.34?2:(v.u<0.49?3:(v.u<0.88?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.93+.37*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:fiddleheads",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/fiddleheads"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "3.05-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
