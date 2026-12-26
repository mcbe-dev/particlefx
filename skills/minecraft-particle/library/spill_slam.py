"""물통 강타 · 응축된 물덩이가 전방에 내려앉으며 양옆으로 납작한 물보라를 길게 밀어냅니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 4.55, 'height': 3.85, 'focus_z': 1.15, 'body': True, 'floor': 0, 'every': 1.91}
SECONDS = 3.82
COLORS = {'k': '152645', 'a': '283978', 'b': '3960b2', 'c': '448fea', 'd': '6adffd', 'e': 'c5fbff', 'f': 'ffffff'}
TILES = [
    (2, 3, """
..ee.
.eddc
ddccb
cbba.
"""),
    (2, 3, """
.edd.
dedcc
cbbba
"""),
    (2, 3, """
..e...
.edd..
ccbbba
"""),
    (1, 4, """
..d.e..
edccaba
"""),
    (2, 4, """
.c...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.77-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.43);"
    "v.d=0.98;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.push=Math.max(0,(v.u-.4)/.6);"
    "v.x=v.hand*(.12+.16*v.ca+(.81+.47*v.q)*v.push);"
    "v.y=.15+1.19*Math.max(0,1-6.25*v.u*v.u)+.23*Math.sin(180*v.push);"
    "v.z=1.84+.23*v.sa+.27*v.push;"
    "v.turn=0;"
    "v.frame=(v.u<0.19?0:(v.u<0.38?1:(v.u<0.51?2:(v.u<0.86?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.21-.32*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spill_slam",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/spill_slam"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.77-v.emitter_age"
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
            }
        }
    }
}
