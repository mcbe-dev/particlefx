"""진흙 수렁 · 대상 양발에 붙은 진흙이 번갈아 늘어졌다가 바닥으로 툭 떨어지며 옆으로 퍼집니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['drift', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.12}
SECONDS = 4.24
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea'}
TILES = [
    (2, 3, """
.ccb.
cbbaa
.aa..
"""),
    (3, 3, """
.dc.
dcb
cba
.ba.
"""),
    (3, 2, """
.d.
cb.
ba.
ba.
aa.
"""),
    (1, 3, """
..b.c..
.ccbbb.
aa.aa..
"""),
    (2, 4, """
a..b.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.98-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.11+.148*v.j);"
    "v.d=0.61;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.out=Math.max(0,(v.u-.69)/.31);"
    "v.x=v.hand*(.17+.08*v.ca+.21*v.out);"
    "v.y=.12+.29*Math.sin(180*Math.min(1,v.u/.69));"
    "v.z=.14+.11*v.sa;"
    "v.turn=0;"
    "v.frame=(v.u<0.16?0:(v.u<0.41?1:(v.u<0.69?2:(v.u<0.87?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.9):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mud_suction",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mud_suction"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 50,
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
