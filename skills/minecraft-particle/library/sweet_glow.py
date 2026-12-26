"""달콤한 여운 · 달콤한 한입 뒤에 입가에서 작은 분홍 하트가 한 번 뛰고 두 볼 옆에 크고 작은 반짝임이 교대로 맺힙니다."""
from pixels import sprite, strip

TAGS = ['icon', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.91}
SECONDS = 3.82
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'f': 'fffbf4'}
TILES = [
    (3, 4, """
..c.
.cb.
"""),
    (2, 2, """
dc.dc
edcdb
cddcb
.cbb.
..a..
"""),
    (1, 2, """
.ed.ed.
edddcdb
edddccb
.cccbb.
..baa..
...a...
"""),
    (3, 3, """
.e.
efe
.e.
"""),
    (2, 2, """
..f..
.efe.
efefe
.ede.
..d..
"""),
    (2, 4, """
e...d
..c..
"""),
    (4, 4, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.77-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(v.j==0?.09:.31+.157*v.j);"
    "v.d=v.j==0?.86:.56;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?0:v.hand*(.29+.16*v.e+.067*v.i);"
    "v.y=v.j==0?1.42+.097*v.s:1.53+.19*v.e+.071*v.i;"
    "v.z=.34+.24*v.u;"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.12?0:v.u<.68?1+Math.mod(Math.floor(v.u*7),2):v.u<.89?1:6):v.u<.24?3:v.u<.63?4:v.u<.84?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?.64:.76+.09*v.i):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sweet_glow",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sweet_glow"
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
                "max_lifetime": "1.77-v.emitter_age"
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
                    "texture_height": 70,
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
