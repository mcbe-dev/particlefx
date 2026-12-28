"""방귀 뿡 · 엉덩이 뒤에서 작은 연두 구름이 한 번 샙니다. 한 박자 쉬었다가 큰 구름이 옆으로 밀려나며 작은 구름들을 밀어냅니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.722}
SECONDS = 5.444
COLORS = {'a': '335630', 'b': '628b30', 'c': '9cbd3c', 'd': 'c9e64b', 'e': 'feffc1', 'g': 'e6a75b'}
TILES = [
    (4, 4, """
.gd.
cddc
.cb.
"""),
    (3, 4, """
.ddc.
dedcb
ccdbb
.bba.
"""),
    (2, 3, """
..ccc...
.dedcbb.
eddddcbb
cdddcccb
.ccbbaa.
"""),
    (1, 3, """
..ddc....
.dedc.dd.
dddcccddc
cdcccccbb
.ccbcbba.
..bba....
"""),
    (2, 4, """
.cd..c..
.dc..ccd
ccc..ccb
.b....b.
"""),
    (3, 4, """
c....c
..b...
...c..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.582-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(v.j==0?.067:.624+.098*v.j);"
    "v.d=v.j==0?1.782:1.083;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.b=Math.clamp((v.t-.843)*1.769,0,1);"
    "v.x=-.224-(v.j==0?.281*v.e+.836*v.b:.831*v.e+.214*Math.sin(v.a));"
    "v.y=.779+.194*v.e+(v.j==0?.231*v.b:.278*v.s*Math.sin(v.a));"
    "v.z=-.243-.419*v.e;"
    "v.turn=17*Math.cos(v.a+329*v.u);"
    "v.frame=(v.u<0.122?0:(v.u<0.246?1:(v.u<0.365?2:(v.u<0.691?3:(v.u<0.842?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?.638:1.267-.123*v.j):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:prank_blast",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/prank_blast"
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
                "max_lifetime": "2.582-v.emitter_age"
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
                    "texture_height": 72,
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
