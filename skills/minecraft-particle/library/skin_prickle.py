"""소름 돋기 · 양쪽 손등에서 돋은 작은 잔털이 팔을 타고 목덜미까지 빠르게 번지고 끝에서 한 번 곤두섭니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.54}
SECONDS = 3.08
COLORS = {'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0'}
TILES = [
    (2, 2, """
cb
"""),
    (2, 2, """
ed
cb
"""),
    (1, 1, """
..e
.ed
dc.
"""),
    (1, 1, """
.e.
.d.
.b.
"""),
    (2, 2, """
d
b
"""),
    (2, 2, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.4-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.109+.126*v.i);"
    "v.d=0.53;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.42+.068*v.s-.133*Math.max(0,v.i-3));"
    "v.y=.75+.16*v.i+.077*v.e;"
    "v.z=.023-.042*v.i;"
    "v.turn=v.hand*(21+18*v.s);"
    "v.frame=v.u<.12?0:v.u<.26?1:v.u<.48?2:v.u<.67?3:v.u<.89?4:5;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.77+.163*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:skin_prickle",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/skin_prickle"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.4-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 36,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
