"""쓴 약 삼키기 · 입 앞에서 초록 방울이 들어간 직후 어깨 옆에 쓴맛을 나타내는 지그재그 두 줄이 떨립니다."""
from pixels import sprite, strip

TAGS = ['icon', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.43}
SECONDS = 2.86
COLORS = {'a': '335630', 'b': '628b30', 'c': '9cbd3c', 'd': 'c9e64b', 'e': 'feffc1', 'g': '8e4dbb', 'x': 'f1adfa'}
TILES = [
    (3, 3, """
dg
cb
"""),
    (2, 2, """
.d.
edc
.ba
"""),
    (3, 3, """
b
"""),
    (2, 1, """
..x.
.gg.
.g..
.gx.
..g.
.g..
"""),
    (2, 1, """
..x.
.x..
.g..
.xx.
..g.
...g
"""),
    (2, 3, """
x..
..g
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
    "v.birth=1.29-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j==0?.08:.43);"
    "v.d=v.j==0?.34:.64;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?.3*(1-v.u):v.hand*(.47+.1*v.e);"
    "v.y=v.j==0?1.29+.19*v.e:1.43+.11*v.s;"
    "v.z=v.j==0?.48-.28*v.u:.02;"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.34?0:v.u<.8?1:2):v.u<.73?3+Math.mod(Math.floor(v.u*12),2):v.u<.89?5:6;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bitter_sip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bitter_sip"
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
                "max_lifetime": "1.29-v.emitter_age"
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
                    "texture_height": 56,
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
