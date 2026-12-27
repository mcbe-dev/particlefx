"""뱀장어 방전 · 물속을 헤엄치듯 굽은 번개가 목표를 한 번 감싸고 위로 풀려나갑니다."""
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 5.98, 'height': 3.85, 'focus_z': 1.84, 'body': True, 'floor': 0, 'every': 2.07}
SECONDS = 4.14
COLORS = {'k': '152645', 'a': '283978', 'b': '3960b2', 'c': '448fea', 'd': '6adffd', 'e': 'c5fbff', 'f': 'ffffff', 'g': 'eeb444', 'x': 'fff475'}
TILES = [
    (1, 1, """
...fx.
..xg..
..gg..
ede...
db....
"""),
    (1, 1, """
.....e
..xxxg
..ge..
ddde..
b.....
"""),
    (1, 2, """
...ee.
..de..
ddg...
.ba...
"""),
    (1, 3, """
..g..x
d..b..
"""),
    (2, 3, """
d..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.93-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,10);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.13+.061*v.j);"
    "v.d=0.98;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.rise=Math.max(0,2*v.u-1);"
    "v.x=.59*Math.sin(466*v.u);"
    "v.y=1.17+.29*Math.cos(467*v.u)+.69*v.rise;"
    "v.z=1.2+2.27*v.e+.47*Math.cos(467*v.u)*v.rise;"
    "v.turn=37+48*Math.cos(467*v.u);"
    "v.frame=(v.u<0.13?0:(v.u<0.39?1:(v.u<0.63?2:(v.u<0.81?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:eel_chain",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/eel_chain"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.573
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 33
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.93-v.emitter_age"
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
                    "texture_height": 40,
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
