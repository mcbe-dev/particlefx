"""걷히는 물안개 · 발밑에 고여 있던 물안개가 앞으로 갈수록 빠르게 양옆으로 갈라지며 좁은 길을 열어 줍니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 4.76, 'height': 3.85, 'focus_z': 1.23, 'body': True, 'floor': 0, 'every': 2.86}
SECONDS = 5.72
COLORS = {'k': '374854', 'a': '53677c', 'b': '688395', 'c': '86a4ac', 'd': 'a4c3c8', 'e': 'bed7d5', 'f': 'e7f1ec'}
TILES = [
    (2, 4, """
.dddc.
ecbcca
"""),
    (1, 3, """
.ceeddd.
eccddbcc
bcbbaabb
"""),
    (1, 3, """
..eeed.
dc..ccbc
.abb..aa
"""),
    (1, 4, """
.e...d.
..c...b
"""),
    (2, 4, """
d....c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.74-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.123*v.i);"
    "v.d=1.42+.1*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.open=Math.clamp((v.u-.27)/.53,0,1);"
    "v.x=v.hand*(.143+(.78+.37*v.r)*v.open);"
    "v.y=.231+.094*v.q+.31*v.open*v.open;"
    "v.z=.36+.349*v.i+.16*Math.sin(v.a)*v.open;"
    "v.turn=v.hand*26*v.open;"
    "v.frame=(v.u<0.13?0:(v.u<0.37?1:(v.u<0.58?2:(v.u<0.84?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.17+.41*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:low_fog_pass",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/low_fog_pass"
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
                "max_lifetime": "2.74-v.emitter_age"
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
                    "texture_height": 50,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
