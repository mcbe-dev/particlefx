"""손키스 · 입술에서 작은 하트가 손바닥까지 내려앉았다가 앞으로 한 번 튀어 오르며 두 조각의 반짝임으로 갈라집니다."""
from pixels import sprite, strip

TAGS = ['icon', 'trail']
PREVIEW = {'width': 4.04, 'height': 3.85, 'focus_z': 0.91, 'body': True, 'floor': 0, 'every': 1.99}
SECONDS = 3.98
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'f': 'fffbf4'}
TILES = [
    (4, 4, """
de
cb
"""),
    (2, 2, """
cd.dc
edcdb
ccdbb
.cbb.
..a..
"""),
    (1, 2, """
.ee.ee.
efedefc
dccddcb
.cdcbb.
..cbb..
...a...
"""),
    (3, 3, """
.e.
efe
.e.
"""),
    (3, 4, """
e..c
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
    "v.birth=1.85-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j==0?.088:1.03);"
    "v.d=v.j==0?.97:.48;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.b=v.j==0?Math.min(1,3*v.u):1;"
    "v.r=v.j==0?Math.max(0,1.48*(v.u-.32)):1;"
    "v.x=.21*v.b+(v.j==0?0:.28*v.hand*v.e);"
    "v.y=1.51-.26*v.b+.42*v.r+.22*Math.sin(180*v.r);"
    "v.z=.29+.17*v.b+1.31*v.r;"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.13?0:v.u<.34?1:v.u<.59?2:v.u<.92?1:3):v.u<.47?3:v.u<.82?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.87):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:blown_kiss",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/blown_kiss"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.85-v.emitter_age"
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
