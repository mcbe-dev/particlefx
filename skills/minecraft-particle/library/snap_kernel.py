"""옥수수 알 터짐 · 작은 옥수수 알들이 불 위에서 불규칙하게 튀며 하얗고 커다란 꽃 모양 팝콘으로 터집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.73, 'every': 2.27}
SECONDS = 4.54
COLORS = {'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0', 'f': 'fffff8'}
TILES = [
    (3, 3, """
cd
dc
"""),
    (2, 2, """
.dc
cdb
.b.
"""),
    (2, 2, """
.ee.
efdd
.dc.
"""),
    (1, 2, """
.ee..
efeed
defde
.dce.
"""),
    (1, 2, """
..ee.
ddeef
efdde
.cdc.
"""),
    (2, 2, """
.dd.
eddc
.cc.
"""),
    (1, 3, """
dc..c
b....
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.13-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.127+.103*v.j+.121*v.q);"
    "v.d=.72+.23*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=Math.clamp((v.u-.25)*1.36,0,1);"
    "v.x=(.17+.38*v.r)*Math.cos(v.a);"
    "v.y=.079+(.491+.345*v.q)*Math.sin(180*v.r);"
    "v.z=(.19+.236*v.r)*Math.sin(v.a);"
    "v.turn=v.a+312*v.r;"
    "v.frame=v.u<.14?0:v.u<.28?1:v.u<.34?2:v.u<.48?3:v.u<.73?4:v.u<.87?5:v.u<.93?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.8):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:snap_kernel",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/snap_kernel"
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
                "max_lifetime": "2.13-v.emitter_age"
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
