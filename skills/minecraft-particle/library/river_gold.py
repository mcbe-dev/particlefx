"""사금 선별 · 물살에 검은 모래알이 떠내려가고 무거운 금 조각만 바닥에 남아 반짝입니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.59}
SECONDS = 5.18
COLORS = {'k': '22222f', 'a': '3c4055', 'b': '595d75', 'c': '7c8298', 'd': 'a4acc0', 'e': 'c8d2e1', 'f': 'f3f8fe', 'g': 'b37928', 'x': 'fcc93c', 'y': 'fff1a1'}
TILES = [
    (1, 1, """
.dc.
bbca
.aa.
"""),
    (1, 2, """
cb.
ba.
"""),
    (1, 2, """
.ca.
..b
"""),
    (1, 2, """
a..b
"""),
    (1, 2, """
.yx.
xgg.
"""),
    (1, 1, """
.y.
yxy
.x.
"""),
    (1, 2, """
g..x
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=2.47-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.08+.063*v.j);"
    "v.d=v.j<4?1.91:.94+.14*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.arc=4*v.u*(1-v.u);"
    "v.flow=v.j<4?0:v.u;"
    "v.x=(.24+.56*v.q)*Math.cos(v.a)+.14*v.flow*Math.sin(v.a);"
    "v.y=.086+.14*v.arc*v.flow;"
    "v.z=(.18+.29*v.q)*Math.sin(v.a)+1.09*v.flow;"
    "v.turn=145*v.flow;"
    "v.frame=v.j<4?(v.u<.22?0:(v.u<.82?4+Math.mod(Math.floor(9*v.u),2):6)):(v.u<.15?0:(v.u<.41?1:(v.u<.78?2:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.87+.14*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:river_gold",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/river_gold"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.47-v.emitter_age"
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
