"""심통 난 볼 · 두 볼 옆의 둥근 선이 도톰해졌다가 한쪽부터 푹 꺼지며 작은 콧김이 샙니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.71}
SECONDS = 3.42
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'g': 'ddeaf1', 'x': '93a8ce'}
TILES = [
    (2, 3, """
dc.
.b.
"""),
    (2, 2, """
.dc
dc.
b..
ab.
"""),
    (2, 1, """
.ddc
dcc.
cb..
ab..
.ab.
"""),
    (2, 2, """
edd.
db..
.ba.
"""),
    (2, 3, """
b.a
"""),
    (2, 2, """
.gg.
gggx
.xx.
"""),
    (2, 3, """
g.x
x..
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
    "v.birth=1.57-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j<2?.11:.81);"
    "v.d=v.j<2?.93+.16*v.j:.52;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j<2?v.hand*(.191+.087*v.s):.119+.434*v.e;"
    "v.y=v.j<2?1.484-.065*v.u*v.u:1.432-.19*v.u;"
    "v.z=v.j<2?.248:.327+.149*v.u;"
    "v.turn=0;"
    "v.frame=v.j<2?(v.u<.18?0:v.u<.35?1:v.u<.72?2:v.u<.89?3:4):v.u<.34?5:v.u<.77?6:7;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.78):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:puffed_sulk",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/puffed_sulk"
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
                "max_lifetime": "1.57-v.emitter_age"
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
                    "texture_height": 64,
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
