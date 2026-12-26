"""술통 따르기 · 술통 꼭지에서 굽은 황금빛 줄기가 잔까지 이어지고 꼭지 쪽부터 줄기가 끊겨 잔에 거품만 남습니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.89, 'every': 1.97}
SECONDS = 3.94
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be'}
TILES = [
    (1, 2, """
edc
dcb
"""),
    (1, 2, """
ddc
ccb
"""),
    (2, 2, """
dc
bb
"""),
    (2, 2, """
d
c
"""),
    (2, 2, """
b
"""),
    (1, 1, """
.ee.
dedc
ccbb
"""),
    (1, 2, """
e..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.83-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.09+.056*v.j);"
    "v.d=0.99;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=v.j/9;"
    "v.x=.39*v.b+.04*v.u;"
    "v.y=-.69*v.b*v.b-.05*v.u;"
    "v.z=.07*v.b;"
    "v.turn=v.j==9?0:59-52*v.b;"
    "v.frame=v.j==9?(v.u<.69?5:6):v.u<.2?0:v.u<.67?1:v.u<.8?2:v.u<.94?3:4;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.77):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cask_tap",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cask_tap"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.83-v.emitter_age"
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
