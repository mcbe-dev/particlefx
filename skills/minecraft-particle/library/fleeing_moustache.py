"""콧수염 대탈출 · 양쪽으로 뻗은 콧수염 끝이 살짝 말립니다. 한쪽이 먼저 떨어진 뒤 수염 두 짝이 날개처럼 펄럭이며 한 쌍이 되어 달아납니다."""
from pixels import sprite, strip

TAGS = ['creature', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.388}
SECONDS = 4.776
COLORS = {'k': '241f36', 'a': '45425e', 'b': '686686'}
TILES = [
    (3, 5, """
..bba.
.aaakk
"""),
    (2, 4, """
.bbbaa.
baaaaak
.kkkkkk
"""),
    (2, 4, """
b...aa.
abbaaak
.akkkkk
..kkk..
"""),
    (2, 4, """
aa.....
ka..ba.
.aaabak
..kkkaa
"""),
    (1, 3, """
a........
aa.......
.kaa.....
..kaaaabk
....kkkaa
"""),
    (2, 4, """
...bbaaa
..aakkkk
.akk....
ak......
"""),
    (3, 5, """
k...a.
.k....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.248-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.123+.156*v.j);"
    "v.d=1.773-.168*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.r=Math.clamp((v.u-.316)*1.571,0,1);"
    "v.x=v.hand*.143-.981*v.r;"
    "v.y=1.458-.151*Math.sin(231*v.r)+.332*v.r;"
    "v.z=.293+.041*v.r;"
    "v.turn=v.hand*(8+13*v.s);"
    "v.frame=v.u<.105?0:v.u<.221?1:v.u<.335?2:v.u<.453?3:v.u<.897?4+Math.mod(Math.floor(17*v.u),2):6;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.641):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:fleeing_moustache",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/fleeing_moustache"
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
                "max_lifetime": "2.248-v.emitter_age"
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
                    "texture_height": 84,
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
