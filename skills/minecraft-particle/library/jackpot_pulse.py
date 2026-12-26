"""대박 예고 · 상자 중앙의 틈으로 빛이 두 차례 빨려 들어가고 모인 빛이 열린 틈을 따라 위로 터집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.54, 'every': 2.22}
SECONDS = 4.44
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'f': 'fff9f8', 'g': 'e99723', 'x': 'ffdb5c', 'y': 'fffacc'}
TILES = [
    (2, 2, """
e
dc
"""),
    (1, 2, """
ccb
dba
"""),
    (1, 1, """
.f.
efe
.e.
"""),
    (1, 1, """
.y.
xyx
.x.
"""),
    (2, 2, """
yx
xg
"""),
    (2, 2, """
g.
.x
"""),
    (2, 2, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=2.08-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<8?.18+.36*Math.floor(v.j/4):.95+.028*(v.j-8));"
    "v.d=v.j<8?.44:.75;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.r=v.j<8?.74*(1-v.u):(.17+.38*v.q)*v.e;"
    "v.x=v.r*Math.sin(90*v.j+22*v.i);"
    "v.y=v.j<8?.11+.49*(1-v.e):.15+(.49+.66*v.q)*v.s+.17*v.u;"
    "v.z=v.r*Math.cos(90*v.j+22*v.i);"
    "v.turn=v.j<8?35*v.j:v.hand*31*v.u;"
    "v.frame=v.j<8?(v.u<.39?0:v.u<.78?1:2):v.u<.23?3:v.u<.52?4:v.u<.79?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:jackpot_pulse",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/jackpot_pulse"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.08-v.emitter_age"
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
