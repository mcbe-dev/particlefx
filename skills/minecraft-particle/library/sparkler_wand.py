"""손불꽃 놀이 · 불꽃놀이 막대를 든 손 옆에서 밝은 점들이 부채꼴로 터지고 짧은 불똥이 비스듬히 떨어집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.07}
SECONDS = 4.14
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3'}
TILES = [
    (2, 2, """
f
e
"""),
    (1, 1, """
.f.
efe
.d.
"""),
    (2, 1, """
e
d
c
"""),
    (2, 2, """
d
b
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
    "v.birth=1.93-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,16);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.071*v.j);"
    "v.d=.36+.18*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=(.22+.33*v.q)*v.e;"
    "v.x=.54+.19*Math.sin(311*v.t)+v.r*Math.cos(v.a);"
    "v.y=1.33+.096*Math.cos(311*v.t)+v.r*Math.sin(v.a)-.27*v.u*v.u;"
    "v.z=.46+.22*v.e*Math.sin(v.j*76);"
    "v.turn=90+v.a-52*v.u;"
    "v.frame=v.u<.17?0:v.u<.31?1:v.u<.61?2:v.u<.82?3:4;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.79):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sparkler_wand",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sparkler_wand"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.873
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 51
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.93-v.emitter_age"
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
                    "texture_height": 30,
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
