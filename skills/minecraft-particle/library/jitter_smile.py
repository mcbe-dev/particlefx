"""어색한 미소 · 억지로 올린 입꼬리가 덜덜 떨리며 귀 옆에서 작은 땀방울이 옆으로 미끄러집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.812}
SECONDS = 3.624
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'g': '87e0fc', 'x': '4288d6'}
TILES = [
    (2, 3, """
bbb
"""),
    (1, 3, """
abbaa
"""),
    (1, 3, """
b...a
.bbb.
"""),
    (1, 3, """
a...a
.cbb.
"""),
    (1, 3, """
a...b
.aba.
"""),
    (2, 2, """
.g.
ggx
.xx
"""),
    (3, 3, """
gx
x.
"""),
    (2, 3, """
g..x
"""),
    (3, 3, """
x
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.672-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(v.j==0?.067:.532);"
    "v.d=v.j==0?1.292:.847;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?.018*Math.sin(v.time*2950)*v.s:-.261-.181*v.e;"
    "v.y=v.j==0?1.448+.007*Math.sin(3501*v.t):1.681-.235*v.u;"
    "v.z=0.267;"
    "v.turn=v.j==0?7*Math.cos(v.time*1044):37*v.s;"
    "v.frame=v.j==0?(v.u<.12?0:v.u<.21?1:v.u<.84?2+Math.mod(Math.floor(v.u*16),3):1):v.u<.46?5:v.u<.76?6:v.u<.92?7:8;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.756):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:jitter_smile",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/jitter_smile"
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
                "max_lifetime": "1.672-v.emitter_age"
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
