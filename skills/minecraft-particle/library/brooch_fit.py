"""브로치 장착 · 가슴 앞에서 금빛 날개 장식이 좌우로 펼쳐지며 중앙의 청록색 원석을 물고 고정됩니다."""
from pixels import sprite, strip

TAGS = ['icon', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.42}
SECONDS = 2.84
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': '2ec497', 'x': '196b72', 'y': '88ffd7'}
TILES = [
    (2, 4, """
...dc...
..dxgc..
..cxxb..
...ba...
"""),
    (1, 3, """
..edeed..
.ecygxbc.
.daggxac.
..bxxab..
...aa....
"""),
    (1, 3, """
dd..ee..de
ecdcyggdcd
.dcdygxcd.
.bcbgxabb.
..aaccaab.
....ba....
"""),
    (3, 3, """
..f...
..e...
ddfed.
.eegc.
..x...
"""),
    (3, 5, """
d..c..
...x..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.08;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=0.13;"
    "v.y=1.18;"
    "v.z=.15+.49*(1-v.e);"
    "v.turn=0;"
    "v.frame=(v.u<0.2?0:(v.u<0.36?1:(v.u<0.78?2:(v.u<0.9?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.74):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:brooch_fit",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/brooch_fit"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.28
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
