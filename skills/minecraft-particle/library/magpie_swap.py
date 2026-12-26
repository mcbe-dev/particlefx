"""까치 바꿔치기 · 흰 비행 흔적과 검은 비행 흔적이 서로 두 번 자리를 바꾸며 앞을 향해 나란히 달립니다."""
from pixels import sprite, strip

TAGS = ['trail', 'magic']
PREVIEW = {'width': 6.0, 'height': 3.85, 'focus_z': 1.85, 'body': True, 'floor': 0, 'every': 1.91}
SECONDS = 3.82
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff'}
TILES = [
    (1, 2, """
..ef.
.edc.
ddc..
ba...
"""),
    (1, 2, """
..cb.
.baa.
baa..
ak...
"""),
    (2, 3, """
.edc
dc..
"""),
    (2, 3, """
.cb.
aa..
"""),
    (3, 3, """
.c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.77-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.13+.121*v.i);"
    "v.d=0.97;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*(.39*Math.cos(360*v.u));"
    "v.y=1.11+.27*v.hand*Math.sin(360*v.u);"
    "v.z=.8+3.03*v.u;"
    "v.turn=v.hand*47*Math.sin(360*v.u);"
    "v.frame=v.u<.62?Math.mod(v.j,2):(v.u<.87?2+Math.mod(v.j,2):4);"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.24-.17*v.i):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:magpie_swap",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/magpie_swap"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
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
                    "0.25*v.size",
                    "0.25*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 40,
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
