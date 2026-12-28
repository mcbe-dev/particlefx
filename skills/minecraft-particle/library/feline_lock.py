"""고양잇눈 포착 · 양옆에서 모인 녹색 빛이 가느다란 눈동자를 가운데 두고 좁아졌다가 위아래로 감깁니다."""
# Spawn at the exact hit point. PREVIEW.floor gives the display height only.
from pixels import sprite, strip

TAGS = ['icon', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.08, 'every': 1.62}
SECONDS = 3.24
COLORS = {'k': '202435', 'a': '41502b', 'b': '54873a', 'c': '8cbf40', 'd': 'dce860', 'e': 'fff1a8', 'f': 'fffff5'}
TILES = [
    (1, 6, """
..................
..................
.ac............ca.
bde............edb
.bc............cb.
..................
..................
"""),
    (1, 6, """
..................
...abb......bba...
.acdde......eddca.
bdeffe......effedb
.bcdde......eddcb.
...abc......ccb...
..................
"""),
    (1, 6, """
......aaaaaa......
...abbckeeckbba...
.acddecakkaceddca.
bdeffeckkkkceffedb
.bcddeckkkkceddcb.
...abccakkaaccb...
......bbbbbb......
"""),
    (1, 6, """
......aaaaaa......
...abbckeeckbba...
.acddecakkaceddca.
..................
.bcddeckkkkceddcb.
...abccakkaaccb...
......bbbbbb......
"""),
    (1, 6, """
......aaaaaa......
...abbckeeckbba...
..................
..................
..................
...abccakkaaccb...
......bbbbbb......
"""),
    (1, 6, """
......aaaaaa......
..................
..................
..................
..................
..................
......bbbbbb......
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 20, 20)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0.05);"
    "v.d=1.16;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=0;"
    "v.y=0;"
    "v.z=0;"
    "v.turn=0;"
    "v.frame=(v.u<0.11?0:(v.u<0.23?1:(v.u<0.72?2:(v.u<0.81?3:(v.u<0.94?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.07):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:feline_lock",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/feline_lock"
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
                "max_lifetime": 1.48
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
                    "0.625*v.size",
                    "0.625*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 20,
                    "texture_height": 120,
                    "uv": [
                        "v.flip<0?20:0",
                        "20*v.frame"
                    ],
                    "uv_size": [
                        "20*v.flip",
                        20
                    ]
                }
            }
        }
    }
}
