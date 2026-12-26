"""유리막 휘기 · 손 앞의 투명한 막이 타격점을 따라 움푹 들어가고 가장자리로 주름이 밀려가며 유리 파편을 흘립니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.8, 'body': True, 'floor': 0, 'every': 1.96}
SECONDS = 3.92
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (3, 4, """
.edc
ca..
"""),
    (2, 3, """
..efd.
.ed..c
dc..ca
c..ba.
"""),
    (1, 3, """
..fedc.
ee..dca
d...bba
..ccba.
"""),
    (2, 3, """
.e..c.
dd...c
....a.
"""),
    (2, 4, """
.d..b
"""),
    (4, 4, """
a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.82-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,10);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.11+.056*v.j);"
    "v.d=0.83;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.hit=Math.sin(180*Math.min(1,1.87*v.u));"
    "v.shake=Math.max(0,2.16*v.u-1.16);"
    "v.x=-.65+.13*v.j+.27*v.ca*v.shake;"
    "v.y=1.16+.11*v.sa+.19*v.s-.66*v.shake*v.shake;"
    "v.z=1.34-.31*v.hit+.21*v.sa*v.shake;"
    "v.turn=v.sa*(28+133*v.shake);"
    "v.frame=(v.u<0.11?0:(v.u<0.32?1:(v.u<0.52?2:(v.u<0.74?3:(v.u<0.91?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.91+.16*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:glass_ripple",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/glass_ripple"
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
                "max_lifetime": "1.82-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            }
        }
    }
}
