"""흑색화약 연막 · 오른손 앞에서 짧게 번쩍인 섬광이 앞으로 굴러가며 검은 화약 연기로 바뀝니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 4.42, 'height': 3.85, 'focus_z': 1.09, 'body': True, 'floor': 0, 'every': 1.81}
SECONDS = 3.62
COLORS = {'k': '211c27', 'a': '38303a', 'b': '544958', 'c': '857077', 'd': 'ac9390', 'e': 'ff9e3d', 'f': 'ffee95'}
TILES = [
    (3, 3, """
.f.
efe
.e.
"""),
    (2, 3, """
.de..
.fedb
bcda.
aa...
"""),
    (1, 2, """
..ccb...
.cdccba.
dcbaacaa
cbakkba.
.bkaaba.
.aaabb..
"""),
    (1, 2, """
..bcba..
.cb..ba.
baa...a.
ba...ak.
.a..ak..
..aaa...
"""),
    (2, 3, """
.a..b.
a..ba.
..k...
"""),
    (3, 4, """
b...
..a.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.2*v.r);"
    "v.d=.87+.45*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.36+(.78*v.ca-.23)*v.e;"
    "v.y=1.12+.57*v.sa*v.e+.33*v.u*v.u;"
    "v.z=.78+(.77+.81*v.q)*v.e;"
    "v.turn=164*v.sa*v.u;"
    "v.frame=(v.u<0.07?0:(v.u<0.22?1:(v.u<0.51?2:(v.u<0.68?3:(v.u<0.86?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.83+.54*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:drum_smoke",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/drum_smoke"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.873
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 17
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.67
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
