"""마음에 내리는 눈 · 가슴의 분홍 하트 한쪽이 얼어붙자 아래 끝에서 작은 눈송이가 떨어지며 흔들립니다."""
from pixels import sprite, strip

TAGS = ['magic', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.39}
SECONDS = 4.78
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'f': 'fffbf4', 'g': '7cc3fa', 'x': '80eaf8'}
TILES = [
    (1, 2, """
.dc.dc.
dccbbcb
.cbbba.
..bba..
...a...
"""),
    (1, 2, """
.dd.dd.
deccddb
cccccbb
.cbbbb.
..bbb..
...a...
"""),
    (1, 2, """
.dd.xx.
deccxxg
cccgxgg
.cbggg.
..bbg..
...g...
"""),
    (1, 2, """
.dx.xx.
degfxgg
cxggxgg
.cgxgg.
..ggg..
...g...
"""),
    (2, 3, """
d...x.
...g..
c.g..g
"""),
    (2, 2, """
x...x
.x.x.
..e..
.x.x.
x...x
"""),
    (2, 3, """
.x.g.
..e..
.g.x.
"""),
    (3, 4, """
x..g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.25-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j==0?.062:.638+.194*v.j);"
    "v.d=v.j==0?1.524:.81;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=-.123+(v.j==0?0:.183*Math.sin(378*v.u+v.a)*v.e);"
    "v.y=v.j==0?1.13:1.004-.671*v.u;"
    "v.z=.22+.048*v.q;"
    "v.turn=v.j==0?0:v.hand*91*v.u;"
    "v.frame=v.j==0?(v.u<.09?0:v.u<.33?1:v.u<.54?2:v.u<.81?3:4):v.u<.57?5:v.u<.81?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?.984:.687):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:heart_snow",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/heart_snow"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.25-v.emitter_age"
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
                    "texture_height": 80,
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
