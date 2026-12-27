"""고백 직전 · 가슴께에서 작은 하트가 점점 빠르게 두근거리며 커지고 마지막 고동에 입술 앞으로 조심스레 떠오릅니다."""
from pixels import sprite, strip

TAGS = ['icon', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.16}
SECONDS = 4.32
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'f': 'fffbf4', 'g': 'fac14c', 'x': 'fff2a9'}
TILES = [
    (2, 3, """
dc.dc
edccb
.cbb.
..a..
"""),
    (1, 2, """
.ed.ed.
eeddedd
dcddccb
.ccbba.
..cba..
...a...
"""),
    (1, 2, """
.fe.ef.
efedfed
edddcdb
.dccbb.
..bca..
...a...
"""),
    (3, 4, """
c..e
d.b.
"""),
    (4, 4, """
b
"""),
    (3, 3, """
.x.
xgx
.g.
"""),
    (3, 4, """
g..e
"""),
    (4, 4, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.02-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j==0?.09:1.16);"
    "v.d=v.j==0?1.59:.52;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.p=Math.abs(Math.sin(482*v.u+668*v.u*v.u));"
    "v.r=Math.clamp((v.u-.56)*2.76,0,1);"
    "v.x=v.j==0?.084*(1-v.r):v.hand*(.12+.26*v.e);"
    "v.y=v.j==0?1.109+.043*v.p+.36*v.r:1.28+.29*v.e;"
    "v.z=v.j==0?.23+.22*v.r:.38;"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.68?(v.p<.62?0:1):v.u<.85?2:v.u<.93?3:4):v.u<.51?5:v.u<.85?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.79):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:confession_beat",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/confession_beat"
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
                "max_lifetime": "2.02-v.emitter_age"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 80,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            }
        }
    }
}
