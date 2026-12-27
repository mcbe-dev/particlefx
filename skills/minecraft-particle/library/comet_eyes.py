"""눈꼬리의 별똥별 · 두 눈꼬리에서 작은 별이 흘러나와 볼을 따라 휘어집니다. 밝은 꼬리가 뒤늦게 위로 젖혀져 사라집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.878}
SECONDS = 3.756
COLORS = {'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'g': '7de5ff', 'x': 'ffffaa'}
TILES = [
    (3, 3, """
..x..
..e..
xedex
.ded.
.e.e.
"""),
    (2, 3, """
..x..gg.
.xexgeed
xexexdd.
.ede..c.
.e.e....
"""),
    (1, 3, """
..x....gg.
.xex..gde.
xexexdecc.
.edeccbb..
.e.e......
"""),
    (1, 4, """
e...g.de.
..d.dc...
..b......
"""),
    (3, 5, """
g...b.
..e...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=1.738-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.115+.137*v.j);"
    "v.d=1.232;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.163+.533*v.e);"
    "v.y=1.61-.42*v.s+.154*v.u;"
    "v.z=0.281;"
    "v.turn=v.hand*(-47+129*v.u);"
    "v.frame=(v.u<0.19?0:(v.u<0.38?1:(v.u<0.64?2:(v.u<0.83?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.789):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:comet_eyes",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/comet_eyes"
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
                "max_lifetime": "1.738-v.emitter_age"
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
