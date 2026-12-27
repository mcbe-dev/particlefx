"""머릿속이 쩍 · 양 관자놀이에서 뻗은 검은 금이 위로 갈라지고 꼭대기에서 흰 섬광이 터집니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.665}
SECONDS = 3.33
COLORS = {'k': '241f36', 'a': '45425e', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'f': 'fffdf0'}
TILES = [
    (3, 3, """
ak
k.
"""),
    (2, 2, """
ka.
.ak
.k.
"""),
    (2, 2, """
.a.a
..k.
.ak.
k..k
"""),
    (1, 1, """
..k.a.
.a.kk.
.kka.k
a.k...
k..a..
"""),
    (1, 3, """
a...k
..a..
"""),
    (2, 3, """
a.k
"""),
    (2, 2, """
.e.
efe
.e.
"""),
    (2, 3, """
e..c
"""),
    (3, 3, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.525-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j<2?.113:.717);"
    "v.d=v.j<2?1.019:.436;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.j<2?v.hand*(.293-.149*v.e):0;"
    "v.y=v.j<2?1.703+.327*v.e:2.101+.108*v.e;"
    "v.z=0.121;"
    "v.turn=v.j<2?v.hand*19:0;"
    "v.frame=v.j<2?(v.u<.17?0:v.u<.34?1:v.u<.56?2:v.u<.77?3:v.u<.89?4:5):v.u<.43?6:v.u<.8?7:8;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:shock_cracks",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/shock_cracks"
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
                "max_lifetime": "1.525-v.emitter_age"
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
