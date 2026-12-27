"""수면 질주 · 발이 닿은 지점마다 물이 납작하게 패이고 두 갈래 흰 꼬리가 뒤로 길어집니다. 다음 발이 닿으면 앞선 물자국이 둥글게 끊깁니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 5.15, 'height': 3.85, 'focus_z': 1.42, 'body': True, 'floor': 0, 'every': 2.653}
SECONDS = 5.306
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (1, 2, """
.....cd
..ecbce
.ebbbbc
.daccb.
..cb...
"""),
    (1, 1, """
...f...
..ee...
.ec....
dd.....
ed.....
.ecc...
..dd...
"""),
    (1, 1, """
...e...
..ed...
.ec....
dc.....
.ed....
..cb...
..cc...
"""),
    (2, 3, """
.d....
..f...
...c..
"""),
    (2, 4, """
e..c..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.533-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.177+.229*v.i);"
    "v.d=1.02+.104*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.side=1-2*Math.mod(v.i,2);"
    "v.x=v.side*.159+v.hand*(.186+.359*v.e);"
    "v.y=.022+.001*v.j;"
    "v.z=.411+.511*v.i-.816*v.u;"
    "v.turn=90-v.h;"
    "v.frame=(v.u<0.167?0:(v.u<0.489?1:(v.u<0.701?2:(v.u<0.856?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.431+.326*v.s):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:skate_wakes",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/skate_wakes"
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
                "max_lifetime": "2.533-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
