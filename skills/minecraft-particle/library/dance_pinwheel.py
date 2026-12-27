"""양손 불꽃춤 · 한 손은 위로 다른 손은 아래로 크게 원을 그려 두 색의 불꽃 꼬리가 몸 양옆을 번갈아 밝힙니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.052}
SECONDS = 4.104
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'g': '5ce4f7', 'x': '368ddb'}
TILES = [
    (1, 1, """
.de.
ecb
.ba.
"""),
    (1, 1, """
.ge.
egx
.xx.
"""),
    (1, 2, """
dcc
bb.
"""),
    (1, 2, """
ggx
xx.
"""),
    (1, 2, """
d..b
"""),
    (1, 2, """
g..x
"""),
    (2, 2, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.912-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.133+.149*v.i);"
    "v.d=0.824;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=58*v.i+129*v.e;"
    "v.x=v.hand*(.619+.233*Math.cos(v.r));"
    "v.y=1.05+.524*v.hand*Math.sin(v.r);"
    "v.z=.206+.145*Math.sin(v.r);"
    "v.turn=v.r;"
    "v.frame=v.u<.29?Math.mod(v.j,2):v.u<.59?2+Math.mod(v.j,2):v.u<.87?4+Math.mod(v.j,2):6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.934):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dance_pinwheel",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dance_pinwheel"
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
                "max_lifetime": "1.912-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 42,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
