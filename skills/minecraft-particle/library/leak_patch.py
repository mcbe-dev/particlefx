"""누유 차단 · 갈라진 틈에서 검은 기름이 새어 나오다 황동 죔쇠가 양쪽에서 조이며 뚝 멎습니다."""
from pixels import sprite, strip

TAGS = ['drift', 'structure']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.95, 'every': 1.72}
SECONDS = 3.44
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'g': '303149', 'x': '17182b'}
TILES = [
    (1, 1, """
ggg
gxx
.x.
"""),
    (2, 1, """
gg
gx
x.
"""),
    (2, 2, """
x
"""),
    (1, 1, """
edc
dcb
cba
"""),
    (1, 1, """
eedd
cccb
bbaa
"""),
    (1, 2, """
d..b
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
    "v.birth=1.58-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j<2?.34:.07+.131*(v.j-2));"
    "v.d=v.j<2?1:.53;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.j<2?v.hand*(.115+.37*(1-v.e)):v.hand*.03;"
    "v.y=v.j<2?0:-.83*v.u*v.u;"
    "v.z=0;"
    "v.turn=0;"
    "v.frame=v.j<2?(v.u<.34?3:v.u<.82?4:v.u<.93?5:6):v.u<.28?0:v.u<.81?1:2;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:leak_patch",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/leak_patch"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.58-v.emitter_age"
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
