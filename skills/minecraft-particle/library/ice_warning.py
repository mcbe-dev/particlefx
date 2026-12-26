"""살얼음 밟기 · 발을 디딘 쪽부터 살얼음에 흰 금이 가고 금 사이로 짙은 물빛이 차오릅니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.72, 'body': True, 'floor': 0, 'every': 2.57}
SECONDS = 5.14
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 3, """
.edd.
eedec
.ccaa
"""),
    (1, 3, """
..eeed..
.edfdecd
dcdbdebc
accddcca
"""),
    (1, 3, """
.edefed.
cddffdce
adcbbfde
.ccdcbca
"""),
    (1, 3, """
.edb.ea.
dcba.bcd
dca..abb
.c...ca.
"""),
    (1, 4, """
.c...b..
a...b..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.45-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.1+.23*v.i+.062*Math.mod(v.j,2));"
    "v.d=1.33+.09*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.221*v.hand;"
    "v.y=.02+.001*v.i;"
    "v.z=.093+.413*v.i;"
    "v.turn=90-v.h;"
    "v.frame=(v.u<0.11?0:(v.u<0.28?1:(v.u<0.49?2:(v.u<0.79?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.11):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ice_warning",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ice_warning"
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
                "max_lifetime": "2.45-v.emitter_age"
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
