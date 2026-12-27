"""그렁그렁 · 아랫눈꺼풀에 맺힌 물기가 떨리다 한쪽 눈물만 볼을 타고 흘러내립니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2}
SECONDS = 4
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'f': 'ffffff'}
TILES = [
    (2, 3, """
cddc
.bb.
"""),
    (1, 2, """
defdc
bdccb
.bb..
"""),
    (2, 2, """
dfed
cdcb
.bc.
"""),
    (2, 2, """
.de.
.ed.
dcd.
.cb.
"""),
    (3, 2, """
d
d
c
"""),
    (2, 3, """
c.b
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
    "v.birth=1.86-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(0.11);"
    "v.d=1.52;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=v.j*Math.clamp((v.u-.48)*2.09,0,1);"
    "v.x=v.hand*(.131+.012*Math.sin(1200*v.u)+.041*v.r);"
    "v.y=1.568+.006*Math.sin(v.u*2600)-.52*v.r*v.r;"
    "v.z=.267+.046*v.r;"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.29?0:v.u<.83?1:v.u<.92?0:5):v.u<.21?0:v.u<.41?1:v.u<.57?2:v.u<.74?3:v.u<.9?4:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.69):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:tear_brim",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/tear_brim"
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
                "max_lifetime": "1.86-v.emitter_age"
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
                    "texture_height": 56,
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
