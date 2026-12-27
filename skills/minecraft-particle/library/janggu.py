"""장구 엇박 · 허리 양옆에서 넓은 붉은 울림과 가느다란 푸른 울림이 엇갈리며 끝에서 한 번 겹칩니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.287}
SECONDS = 4.574
COLORS = {'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'g': '61cdf0', 'x': '2385a4'}
TILES = [
    (2, 4, """
..dc..
dc..bb
"""),
    (1, 2, """
..ddcc.
.cc..bb
dc.....
b......
cc...bb
.bbbbb.
"""),
    (1, 2, """
..xxg..
.x...g.
g.....x
......x
g....g.
.xggg..
"""),
    (2, 3, """
.gg..
g..x.
...x.
xxg..
"""),
    (2, 4, """
d..c.
..b..
"""),
    (2, 4, """
g....x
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
    "v.birth=2.147-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(v.j<4?.088+.246*v.j+.112*Math.mod(v.j,2):1.251);"
    "v.d=0.652;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.335+.579*v.e);"
    "v.y=.931+.098*Math.sin(v.t*818+v.a);"
    "v.z=0.126;"
    "v.turn=v.hand*17*v.u;"
    "v.frame=v.u<.11?0:v.u<.41?(v.hand>0?1:3):v.u<.69?(v.hand>0?1:2):v.hand>0?4:5;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.hand>0?1.145:.939):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:janggu",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/janggu"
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
                "max_lifetime": "2.147-v.emitter_age"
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
