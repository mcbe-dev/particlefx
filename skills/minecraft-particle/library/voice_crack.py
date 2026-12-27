"""음이탈 · 곧게 올라가던 금빛 음표가 높은음에서 꺾이고 음표 머리와 꼬리가 따로 떨어집니다."""
from pixels import sprite, strip

TAGS = ['icon', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.77}
SECONDS = 3.54
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'g': 'b83a52', 'x': 'f27565'}
TILES = [
    (3, 3, """
de
db
"""),
    (1, 1, """
...ee
...db
...d.
.eed.
dcd..
.a...
"""),
    (1, 1, """
...ee
...db
..c..
.edd.
dcd..
.a...
"""),
    (2, 2, """
..xg
..gg
.g..
"""),
    (2, 2, """
.xg.
ggga
.aa.
"""),
    (2, 3, """
x..g
"""),
    (3, 3, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.63-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j==0?.09:.74);"
    "v.d=v.j==0?.67:.61;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.j==0?.396*v.e:.396+v.hand*.31*v.e;"
    "v.y=v.j==0?1.46+.61*v.e:2.07+.091*v.hand-.72*v.u*v.u;"
    "v.z=0.346;"
    "v.turn=v.j==0?7:122*v.hand*v.u;"
    "v.frame=v.j==0?(v.u<.21?0:v.u<.74?1:2):v.u<.64?(v.hand==1?3:4):v.u<.86?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:voice_crack",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/voice_crack"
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
                "max_lifetime": "1.63-v.emitter_age"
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
                    "texture_height": 56,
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
