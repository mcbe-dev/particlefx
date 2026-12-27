"""벼락 맞은 땅 · 땅에 박힌 전기가 나무뿌리처럼 네 갈래로 뻗어 나갑니다. 바깥부터 반짝이는 잔금이 사라집니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.09}
SECONDS = 4.18
COLORS = {'k': '191b40', 'a': '34326d', 'b': '5554aa', 'c': '7c79ea', 'd': 'b6a4ff', 'e': 'e1d0ff', 'f': 'fffefa'}
TILES = [
    (3, 3, """
.ed.
.fc.
ec..
"""),
    (1, 2, """
...fff.
.d.f.c.
..ffc..
.ef..d.
ef.....
"""),
    (1, 1, """
.f...cf
..f.f..
...ff..
.cef.ed
.ef....
.f.....
fe.....
"""),
    (1, 3, """
..d..e.
...fc..
.ce..d.
.c.....
"""),
    (2, 4, """
c...a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.97-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.119+.063*v.j);"
    "v.d=1.46-.027*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.ang=90*Math.mod(v.j,4)+17;"
    "v.seg=Math.floor(v.j/4);"
    "v.x=Math.cos(v.ang)*(.25+.49*v.seg);"
    "v.y=.018+.001*v.j;"
    "v.z=Math.sin(v.ang)*(.25+.49*v.seg);"
    "v.turn=90-v.h+v.ang-51;"
    "v.frame=(v.u<0.16?0:(v.u<0.37?1:(v.u<0.71?2:(v.u<0.89?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.16):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bolt_root",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bolt_root"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.97-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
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
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
