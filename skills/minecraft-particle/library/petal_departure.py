"""꽃잎으로 돌아가기 · 발치에서부터 옅은 꽃잎들이 솟아 몸의 윤곽을 따라 드러나고 한쪽으로 기울며 날아갑니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['drift', 'magic']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.56}
SECONDS = 5.12
COLORS = {'k': '432038', 'a': '822a4b', 'b': 'ba4365', 'c': 'f27489', 'd': 'ff9da2', 'e': 'ffd6c0', 'f': 'fff8e6'}
TILES = [
    (2, 2, """
.ed.
ccb
ba.
"""),
    (1, 2, """
.fee.
edddb
dcba.
"""),
    (1, 2, """
..ee.
.ddba
ca...
"""),
    (2, 3, """
.dc.
ba..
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
    "v.birth=2.42-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,16);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.07+.061*v.j);"
    "v.d=.81+.31*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.37*v.sa+.74*v.u*v.u+.09*Math.sin(360*v.u+v.a);"
    "v.y=.11+.092*v.j+.29*v.s+.31*v.u;"
    "v.z=.34*v.ca+.21*v.u*v.sa;"
    "v.turn=v.a+149*v.u+41*Math.sin(395*v.u);"
    "v.frame=(v.u<0.14?0:(v.u<0.46?1:(v.u<0.67?2:(v.u<0.89?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.74+.23*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:petal_departure",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/petal_departure"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.873
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 51
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.42-v.emitter_age"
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
