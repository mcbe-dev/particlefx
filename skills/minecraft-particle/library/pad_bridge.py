"""수련잎 징검다리 · 접힌 수련잎이 앞쪽으로 한 장씩 펴져 발 디딜 자리를 만들고 첫 잎부터 다시 접힙니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 5.6, 'height': 3.85, 'focus_z': 1.63, 'body': True, 'floor': 0, 'every': 3.21}
SECONDS = 6.42
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6'}
TILES = [
    (3, 5, """
.bcb.
.aba.
"""),
    (2, 4, """
..dcba.
.cdba..
.ccba..
..aba..
"""),
    (1, 2, """
...edca..
.dccbbac.
.ccbba...
dcbaa....
cbbaaaba.
bbcbcbba.
.baaaba..
...aaa...
"""),
    (1, 1, """
..edcdc...
.dccbcab..
.ccdbba...
dcbbbba...
cdbbaa....
bccbbbaaa.
.bcabcbaa.
.caabaab..
..baaaa...
"""),
    (2, 3, """
..dc.a..
.dbba...
..cb....
b..aaa.
..a....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=3.09-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.1+.214*v.j);"
    "v.d=1.88;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.184*v.hand;"
    "v.y=0.036;"
    "v.z=.61+.677*v.j;"
    "v.turn=90-v.h+34*v.hand;"
    "v.frame=(v.u<0.08?0:(v.u<0.19?1:(v.u<0.32?2:(v.u<0.83?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.44):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pad_bridge",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pad_bridge"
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
                "max_lifetime": "3.09-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
