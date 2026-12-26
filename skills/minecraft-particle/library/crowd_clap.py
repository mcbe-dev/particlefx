"""관객 박수 · 관객 머리 위에서 손바닥 두 개가 마주쳤다 두 번 벌어지고 손끝에서 작은 선이 튑니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.63}
SECONDS = 3.26
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0'}
TILES = [
    (2, 3, """
..ed.
.dcdb
.edcb
.dcba
"""),
    (3, 2, """
.dd.
eddb
eecc
eddb
.cba
.ab.
"""),
    (2, 1, """
..d.e.
...c..
.e....
..eed.
.deeb.
.decb.
.cba..
.ab...
"""),
    (3, 2, """
..d.
....
.ec.
.cba
.ab.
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
    "v.birth=1.49-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(0.11);"
    "v.d=1.17;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.clap=Math.sin(540*v.u)*Math.sin(540*v.u);"
    "v.x=v.hand*(.22-.109*v.clap);"
    "v.y=2.15+.08*v.clap;"
    "v.z=0;"
    "v.turn=v.hand*(36-17*v.clap);"
    "v.frame=v.u>.96?4:v.u>.88?3:v.clap>.8?2:v.clap>.55?1:0;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.87):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crowd_clap",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/crowd_clap"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.49-v.emitter_age"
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
