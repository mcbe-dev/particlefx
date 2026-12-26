"""재유 털기 · 작업 중인 도기 윗면을 한 번 쓸면 옅은 잿가루가 한쪽으로 말려 나가며 안쪽 청록색 광택이 드러납니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.78}
SECONDS = 3.56
COLORS = {'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'g': '1d9e96', 'x': '78f4de'}
TILES = [
    (2, 3, """
bcd
cba
"""),
    (2, 2, """
.de.
ddcb
.ba.
"""),
    (1, 2, """
.ded.
edcb.
.cb.a
"""),
    (2, 3, """
e..c
.b..
"""),
    (2, 3, """
d..b
"""),
    (3, 3, """
b
"""),
    (2, 2, """
.x.
xgx
.g.
"""),
    (2, 3, """
x..g
"""),
    (3, 3, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.64-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.11+.112*v.i+.06*Math.mod(v.j,2));"
    "v.d=v.hand==1?.66:.52;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=v.hand==1?v.e:0;"
    "v.x=(v.i-2.5)*.137+.41*v.r;"
    "v.y=.78+.28*v.r+.17*Math.sin(v.r*360);"
    "v.z=.2*v.r*Math.cos(v.a);"
    "v.turn=v.hand==1?186*v.r:0;"
    "v.frame=v.hand==1?Math.min(5,Math.floor(6*v.u)):v.u<.37?6:v.u<.83?7:8;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:kiln_dust",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/kiln_dust"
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
                "max_lifetime": "1.64-v.emitter_age"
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
                    "0.25*v.size",
                    "0.25*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 72,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            }
        }
    }
}
