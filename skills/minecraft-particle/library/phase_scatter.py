"""위상 이탈 · 다리에서 머리까지 청록색 픽셀이 떼어져 한 방향으로 밀려나며 사라집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.38}
SECONDS = 4.76
COLORS = {'k': '1e1a49', 'a': '273468', 'b': '2d5481', 'c': '178998', 'd': '37c6c1', 'e': '82f3e6', 'f': 'e5fffa'}
TILES = [
    (1, 1, """
..e.
.ed.
.c..
"""),
    (1, 1, """
feee
eddd
cccb
baaa
"""),
    (1, 1, """
eff.
ddc.
.ba.
"""),
    (1, 2, """
..d.
.bb.
"""),
    (1, 2, """
..b.
.a..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=2.24-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,26);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.08+.051*v.j);"
    "v.d=.69+.06*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.wind=v.u*v.u*(.71+.81*v.q);"
    "v.x=(.37-.11*Math.floor(v.j/18))*Math.cos(v.a)-.66*v.wind;"
    "v.y=.12+.174*Math.floor(v.j/3)+.29*v.u+.08*v.s;"
    "v.z=.28*Math.sin(v.a)+.29*v.wind;"
    "v.turn=0;"
    "v.frame=v.u<.14?0:(v.u<.42?1:(v.u<.63?2:(v.u<.84?3:4)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.76+.35*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:phase_scatter",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/phase_scatter"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 81
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.24-v.emitter_age"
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
