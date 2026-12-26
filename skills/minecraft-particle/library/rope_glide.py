"""강하 유도선 · 높은 전방 지점에서 묵직한 매듭이 사선으로 줄지어 빠르게 내려와 손 앞으로 접힙니다."""
from pixels import sprite, strip

TAGS = ['trail', 'structure']
PREVIEW = {'width': 6.03, 'height': 3.85, 'focus_z': 1.86, 'body': True, 'floor': 0, 'every': 1.93}
SECONDS = 3.86
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea'}
TILES = [
    (1, 1, """
..ee.
.edce
dcacc
bdbab
.ba..
"""),
    (2, 2, """
.ed.
dcca
bbb.
"""),
    (2, 3, """
.d.
.b.
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.79-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,10);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.08+.07*v.j);"
    "v.d=0.67;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.l=1-v.u;"
    "v.x=.38+.48*v.l;"
    "v.y=1.09+1.66*v.l*v.l;"
    "v.z=.7+3.14*v.l;"
    "v.turn=55+37*v.u;"
    "v.frame=(v.u<0.55?0:(v.u<0.79?1:(v.u<0.92?2:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.11-.28*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rope_glide",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rope_glide"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.573
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 33
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.79-v.emitter_age"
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
