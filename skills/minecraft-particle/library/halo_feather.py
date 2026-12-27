"""날개 돋기 직전 · 양쪽 어깨뼈를 따라 작은 금빛 핀깃이 솟고 하얀 깃털이 차례로 떨어집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.11}
SECONDS = 4.22
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'g': 'e6edf6', 'x': 'c2d4e9'}
TILES = [
    (2, 2, """
ec
ba
"""),
    (1, 1, """
..g.
.egd
gdba
"""),
    (1, 1, """
..gg
.ggx
ged.
.c..
"""),
    (1, 1, """
.gg.
ggx.
.eca
"""),
    (1, 1, """
g..
.x.
..b
"""),
    (1, 2, """
g..x
"""),
    (2, 2, """
x
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.97-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.09+.148*v.i);"
    "v.d=1.51-.12*v.i;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.r=Math.max(0,(v.u-.47)/.53);"
    "v.x=v.hand*(.25+.163*v.i+.113*v.s+.19*v.r*Math.sin(360*v.r));"
    "v.y=1.09+.106*v.i+.21*v.s-.79*v.r*v.r;"
    "v.z=-.25-.22*v.u;"
    "v.turn=v.hand*(22+95*v.r);"
    "v.frame=v.u<.11?0:v.u<.28?1:v.u<.52?2:v.u<.72?3:v.u<.84?4:v.u<.94?5:6;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:halo_feather",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/halo_feather"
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
                "max_lifetime": "1.97-v.emitter_age"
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
