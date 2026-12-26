"""결정 탄띠 · 여섯 개의 마력 결정이 왼편에서 오른손으로 옮겨가며 하나씩 앞을 향해 발사됩니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 5.81, 'height': 3.85, 'focus_z': 1.76, 'body': True, 'floor': 0, 'every': 2.36}
SECONDS = 4.72
COLORS = {'k': '291831', 'a': '482650', 'b': '70408c', 'c': 'a85fd3', 'd': 'e985ed', 'e': 'fbc5ff', 'f': 'fffff4'}
TILES = [
    (1, 1, """
..e..
.edb.
dcaba
.cba.
..a..
"""),
    (1, 1, """
..e..
.efc.
edfcd
.edc.
..d..
"""),
    (2, 2, """
.f.
efc
.d.
"""),
    (3, 3, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.22-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.08+.057*v.j);"
    "v.d=1.06+.103*v.j;"
    "v.wait=Math.clamp(1-1.68*v.time/(.88+.174*v.j),0,1);"
    "v.fire=Math.clamp((v.time-.55-.103*v.j)/.51,0,1);"
    "v.x=(-.81+.16*v.j)*v.wait+.34*(1-v.wait);"
    "v.y=1.03-.11*v.sa*v.wait+.16*v.fire;"
    "v.z=.93+.19*v.wait+2.71*v.fire;"
    "v.turn=0;"
    "v.frame=v.time<.46+.103*v.j?0:(v.fire<.37?1:(v.fire<.84?2:3));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.88):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:shard_magazine",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/shard_magazine"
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
                "max_lifetime": "2.22-v.emitter_age"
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
                    "texture_height": 32,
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
