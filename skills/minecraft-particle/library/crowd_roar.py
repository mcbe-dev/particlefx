"""함성 폭발 · 캐릭터가 크게 외치는 순간 입 앞의 짧은 흰 선이 양옆으로 뻗고 더 넓은 두 번째 울림이 뒤따릅니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.58}
SECONDS = 3.16
COLORS = {'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'f': 'fffdf0'}
TILES = [
    (3, 3, """
ec
bd
"""),
    (1, 2, """
..de.
.ec..
bc...
"""),
    (1, 2, """
...fe
..ed.
.dc..
bc...
"""),
    (1, 2, """
...e.
..d..
.b...
b....
"""),
    (2, 3, """
d..b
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
    "v.birth=1.44-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.14+.31*Math.floor(v.i/2)+.083*Math.mod(v.i,2));"
    "v.d=0.61;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.11+(.74+.16*v.i)*v.e);"
    "v.y=1.49+.31*v.s*(1-2*Math.mod(v.i,2));"
    "v.z=.29+.63*v.e;"
    "v.turn=v.hand*(14+76*Math.mod(v.i,2));"
    "v.frame=v.u<.12?0:v.u<.28?1:v.u<.52?2:v.u<.74?3:v.u<.87?4:5;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crowd_roar",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/crowd_roar"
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
                "max_lifetime": "1.44-v.emitter_age"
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
                    "texture_height": 48,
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
