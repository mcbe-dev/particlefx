"""흰 입김 · 입에서 짧게 나온 하얀 숨이 앞으로 퍼지며 서서히 위로 말려 올라갑니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.41}
SECONDS = 4.82
COLORS = {'k': '48536c', 'a': '7489a4', 'b': '8ea2ba', 'c': 'a2b6ce', 'd': 'c6d4e0', 'e': 'e4ecf4', 'f': 'fcffff'}
TILES = [
    (3, 4, """
.ed
cc.
"""),
    (2, 3, """
..e..
decde
.dccc
.bbc.
"""),
    (1, 2, """
..fee..
eefdeed
de...cc
.d...bc
..ccb..
"""),
    (1, 3, """
.ed..d.
c.....d
.c...b.
"""),
    (2, 4, """
d....c
..b...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.29-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.104*v.j);"
    "v.d=1.07+.17*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.07*v.hand*v.e+.12*Math.sin(v.a)*v.u;"
    "v.y=1.536+.27*v.u*v.u+.091*v.q*v.e;"
    "v.z=.327+.87*v.e+.17*v.r*v.u;"
    "v.turn=v.hand*43*v.u;"
    "v.frame=(v.u<0.12?0:(v.u<0.29?1:(v.u<0.58?2:(v.u<0.84?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.42+.66*v.e):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:frost_mouth",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/frost_mouth"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.273
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.29-v.emitter_age"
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
