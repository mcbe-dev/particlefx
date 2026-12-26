"""회오리 침강 · 공중을 크게 휘젓던 회오리의 줄기들이 전방 한 점으로 빨려 들어가 바닥에서 멎습니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'cloud']
PREVIEW = {'width': 5.43, 'height': 3.85, 'focus_z': 1.57, 'body': True, 'floor': 0, 'every': 2.28}
SECONDS = 4.56
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (1, 3, """
...deed.
.edcccca
dcb..ba.
ba......
"""),
    (2, 3, """
..eeec
.debba
bba...
"""),
    (2, 4, """
.dcb.
ba...
"""),
    (3, 4, """
.db
"""),
    (4, 4, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.14-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.1+.054*v.j);"
    "v.d=1.06;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.l=1-v.u;"
    "v.theta=v.a+488*v.u;"
    "v.x=(.97*v.l+.07)*Math.sin(v.theta);"
    "v.y=.14+(1.78+.24*v.q)*v.l*v.l;"
    "v.z=2.25+(.97*v.l+.07)*Math.cos(v.theta);"
    "v.turn=58*Math.sin(v.theta);"
    "v.frame=(v.u<0.31?0:(v.u<0.51?1:(v.u<0.74?2:(v.u<0.92?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.88+.42*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:funnel_sink",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/funnel_sink"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 45
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.14-v.emitter_age"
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
