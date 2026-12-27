"""하트 불꽃 · 붉은 혜성 한 발이 머리 위에서 하트 모양으로 벌어집니다. 테두리부터 타들어가며 바깥으로 불똥이 낙하합니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.261}
SECONDS = 4.522
COLORS = {'a': '77391f', 'd': 'ffd85b', 'e': 'fff6be', 'g': 'fc3359', 'x': 'ffafa4', 'y': 'be2862'}
TILES = [
    (4, 4, """
.dg.
.g.
.y.
.a.
"""),
    (1, 2, """
..........
..........
..........
..........
..........
..yggggy..
...yggy...
....yy....
"""),
    (1, 2, """
..........
..........
..........
gggggggggg
.yggggggy.
..yggggy..
...yggy...
....yy....
"""),
    (1, 2, """
..gg..gg..
.gxggggxg.
gyggggggyg
gggggggggg
.yggggggy.
..yggggy..
...yggy...
....yy....
"""),
    (1, 2, """
..gg..gg..
.g......g.
gy......yg
gg......gg
.yg....gy.
...g..g...
....gg....
....yy....
"""),
    (1, 2, """
..g....g..
.g......g.
x........x
..........
.y......y.
..........
...g..g...
....yy....
"""),
    (4, 4, """
ge.
.gd
..a
"""),
    (3, 5, """
e...g
.y...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.121-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,10);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(v.j==0?.059:1.001);"
    "v.d=v.j==0?1.484:.848;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.j==0?0:(.254+.547*v.e)*Math.cos(36*v.j);"
    "v.y=v.j==0?.313+1.932*Math.min(1,v.u*2.413):2.251+(.218+.454*v.e)*Math.sin(36*v.j)-.571*v.u*v.u;"
    "v.z=-0.197;"
    "v.turn=v.j==0?0:36*v.j-42*v.u;"
    "v.frame=v.j==0?(v.u<.39?0:v.u<.48?1:v.u<.56?2:v.u<.72?3:v.u<.84?4:5):v.u<.54?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1.237:.761):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:heart_firework",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/heart_firework"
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
                "max_lifetime": "2.121-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 96,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
