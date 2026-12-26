"""모래 잠행 · 발 앞에서 모래가 연달아 들썩이고 자갈이 양옆으로 굴러 떨어집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'cloud']
PREVIEW = {'width': 6.64, 'height': 3.85, 'focus_z': 2.16, 'body': True, 'floor': 0, 'every': 2.15}
SECONDS = 4.3
COLORS = {'k': '4a3024', 'a': '7e5030', 'b': 'a66836', 'c': 'c4864f', 'd': 'e9b761', 'e': 'ffd987', 'f': 'fff0b3'}
TILES = [
    (2, 4, """
...ec...
.ceddb..
bcbaaaa.
"""),
    (1, 3, """
...efee...
..feeedb..
.edddcddc.
dccbccaabb
.bba.aab..
"""),
    (1, 3, """
..f....c..
.fee...dd.
.edc.beec.
..cbadccb.
.b..ab..a.
"""),
    (1, 4, """
e......d.
...b..de.
..c..b...
.....a...
"""),
    (3, 4, """
..ed.
.fedb
.ddb.
..ba.
"""),
    (4, 5, """
.e.
.b.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.01-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,19);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.08+.054*v.j);"
    "v.d=.54+.14*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.08+(.46+.29*v.q)*v.e);"
    "v.y=v.u<.43?(.13+.20*Math.sin(418*v.u)):(.11+(.26+.33*v.q)*Math.sin(180*(v.u-.43)/.57));"
    "v.z=.66+.19*v.j+.28*v.u;"
    "v.turn=v.hand*(v.u<.43?9:330*(v.u-.43));"
    "v.frame=v.u<.11?0:(v.u<.29?1:(v.u<.43?2:(v.u<.49?3:(v.u<.86?4:5))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.93+.21*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:burrow_run",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/burrow_run"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.023
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 60
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.01-v.emitter_age"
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
                    "texture_height": 72,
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
