"""불붙은 발걸음 · 발에 묻은 재가 걸음을 따라 좌우로 한 움큼씩 떨어지고 바닥에 닿은 자리에서 불티가 잠깐 살아납니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.13}
SECONDS = 4.26
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '514954', 'x': '806a69', 'y': 'b29783'}
TILES = [
    (1, 2, """
..xx.
xgga.
.aka.
"""),
    (1, 2, """
.xg..
ygaa.
.ga.a
"""),
    (1, 2, """
.y..c
cbagb
.gaa.
"""),
    (1, 2, """
...e.
..fdc
.edcb
ccbab
"""),
    (1, 2, """
..d..
.de.c
.eeb.
cbbba
"""),
    (1, 2, """
e...c
..d..
..cba
"""),
    (2, 3, """
c..a
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.99-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.time=v.t-(.12+.143*v.j);"
    "v.d=0.69;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.fly=Math.min(1,v.u/.34);"
    "v.flare=Math.max(0,(v.u-.47)/.53);"
    "v.x=v.hand*(.22+.312*v.fly+.041*v.ca*v.e);"
    "v.y=.122+.216*(1-v.fly*v.fly)+.078*v.flare;"
    "v.z=.131-.305*v.fly-.098*v.flare;"
    "v.turn=v.ca*28*(1-v.fly);"
    "v.frame=(v.u<0.12?0:(v.u<0.25?1:(v.u<0.34?2:(v.u<0.5?3:(v.u<0.63?4:(v.u<0.77?5:(v.u<0.88?6:7)))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.89+.11*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:coal_track",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/coal_track"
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
                "max_lifetime": "1.99-v.emitter_age"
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
                    "0.25*v.size",
                    "0.25*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 64,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            }
        }
    }
}
