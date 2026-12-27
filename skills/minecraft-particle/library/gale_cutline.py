"""칼바람 연격 · 정면에 세운 얇은 바람의 날이 세 차례 번갈아 기울면서 먼 곳까지 차례로 뻗습니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 5.96, 'height': 3.85, 'focus_z': 1.83, 'body': True, 'floor': 0, 'every': 2.12}
SECONDS = 4.24
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (1, 2, """
..ef.
.edc.
dcb..
ba...
"""),
    (1, 2, """
..fee
.edcb
ccba.
ba...
"""),
    (1, 3, """
.ed..c
b..a..
"""),
    (2, 3, """
d..b
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.98-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.13+.055*v.j+.096*Math.floor(v.j/5));"
    "v.d=0.69;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.handed=1-2*Math.mod(Math.floor(v.j/5),2);"
    "v.x=(Math.mod(v.j,5)-2)*.17*v.handed;"
    "v.y= .74+.187*Math.mod(v.j,5)+.16*v.s;"
    "v.z=1.13+2.51*v.e;"
    "v.turn=v.handed*11;"
    "v.frame=(v.u<0.14?0:(v.u<0.39?1:(v.u<0.59?2:(v.u<0.78?3:4))));"
    "v.flip=v.handed;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:gale_cutline",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/gale_cutline"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 45
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.98-v.emitter_age"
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
