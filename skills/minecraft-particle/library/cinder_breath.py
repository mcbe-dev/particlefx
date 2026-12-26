"""연기 흡입 · 검은 연기가 목 가까이 들어왔다가 코앞에서 잿빛 연기 두 갈래로 짧게 빠져나갑니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.21}
SECONDS = 4.42
COLORS = {'k': '2a252f', 'a': '413d49', 'b': '56515a', 'c': '6c6670', 'd': '958f90', 'e': 'b5adb1', 'f': 'ded9d6'}
TILES = [
    (2, 3, """
.ba.
kba.
"""),
    (1, 2, """
.cbb.
bbaa.
.akk.
"""),
    (1, 2, """
.dcc.
dbcb
.ba.
"""),
    (1, 3, """
d..c.
..bb.
"""),
    (1, 3, """
.c..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.09-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.12+.141*v.i);"
    "v.d=1.34;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.inhale=Math.clamp(v.u/.4,0,1);"
    "v.out=Math.clamp((v.u-.48)/.52,0,1);"
    "v.x=v.hand*(.48-.43*v.inhale+.31*v.out);"
    "v.y=1.136+.34*v.inhale+.109*v.out;"
    "v.z=.439+.42*v.out;"
    "v.turn=v.hand*(18-51*v.out);"
    "v.frame=(v.u<0.21?0:(v.u<0.44?1:(v.u<0.69?2:(v.u<0.87?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.61+.17*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cinder_breath",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cinder_breath"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.09-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
