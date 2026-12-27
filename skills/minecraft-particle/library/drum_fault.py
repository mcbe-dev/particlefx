"""발구름 울림 · 무거운 한 발에 바닥의 돌이 가까운 곳부터 차례로 튀어 오르고 두 번째 파동은 낮게 퍼집니다."""
# Spawn at the exact surface impact coordinates.
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.91}
SECONDS = 3.82
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea'}
TILES = [
    (1, 3, """
.edc.
dcbaa
"""),
    (1, 3, """
.dccba
cbaak.
"""),
    (2, 3, """
.cb.
aa.
"""),
    (2, 3, """
b..a
"""),
    (3, 3, """
a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.41*v.q);"
    "v.d=.81+.23*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.l=1-v.u;"
    "v.x=v.sa*(.16+1.03*v.e);"
    "v.y= .133+(.86+.44*v.q)*Math.abs(Math.sin(359*v.u))*v.l;"
    "v.z=v.ca*(.16+1.03*v.e);"
    "v.turn=v.sa*157*v.e;"
    "v.frame=(v.u<0.16?0:(v.u<0.31?1:(v.u<0.51?2:(v.u<0.77?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:drum_fault",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/drum_fault"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.77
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
