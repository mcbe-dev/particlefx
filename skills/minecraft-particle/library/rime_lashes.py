"""속눈썹 성에 · 눈가에 맺힌 성에가 뾰족하게 자라다 눈을 깜빡이는 순간 갈라져 떨어집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.21}
SECONDS = 4.42
COLORS = {'k': '263456', 'a': '47668b', 'b': '7598bb', 'c': '99bfdc', 'd': 'b9def2', 'e': 'e3f6ff', 'f': 'ffffff'}
TILES = [
    (1, 3, """
.dce.
.b..
"""),
    (1, 2, """
.feee
cbbdc
.c.b.
"""),
    (1, 2, """
fefee.
ccbdcc
.d.c.d
.b.d..
"""),
    (1, 3, """
f..e.
.b..d
"""),
    (1, 3, """
.c..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.09-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.1+.06*v.j);"
    "v.d=1.76;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.drop=Math.max(0,(v.u-.67)/.33);"
    "v.x=v.hand*(.159+.17*v.drop);"
    "v.y=1.604-.61*v.drop*v.drop;"
    "v.z=0.284;"
    "v.turn=v.hand*120*v.drop;"
    "v.frame=(v.u<0.14?0:(v.u<0.29?1:(v.u<0.67?2:(v.u<0.84?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.54):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rime_lashes",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rime_lashes"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.09-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
