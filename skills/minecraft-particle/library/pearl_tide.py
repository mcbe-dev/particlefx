"""진주 채취 · 조개가 입을 벌리고 분홍 진주를 띄워 올립니다. 껍데기가 닫히면 진주가 한 번 빛납니다."""
from pixels import sprite, strip

TAGS = ['glow', 'structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.45}
SECONDS = 4.9
COLORS = {'k': '271f48', 'a': '503778', 'b': '8750ad', 'c': 'b87fce', 'd': 'f8a6bf', 'e': 'ffe0dc', 'f': 'ffffff', 'g': '86ffec', 'x': '39cfce'}
TILES = [
    (2, 5, """
..dcccd..
.daabaab.
.bbbaabb.
..aaaaa..
"""),
    (1, 4, """
...efffe...
.eddcdcdde.
ebcbcbbcbbd
.abbbbbbaa.
..kkaaaak..
"""),
    (1, 3, """
...eedee...
.eddcbcdde.
dcbcbbcbcbb
bbdddddddbb
..kaaaak...
.eeddcddde.
.babcccbaa.
..kaaaaak..
"""),
    (1, 1, """
...eedeed...
.eedccdcdee.
.dcbcbbcbcb.
.bcdddedccb.
..bddddcbb..
..kbaaabk...
..a....a....
.eedddddde..
dbcccccccbbd
.abbbbbbbba.
..kkaaaakk..
"""),
    (2, 6, """
.c..b....c
..b...a...
"""),
    (5, 5, """
.ff.
fged
gddb
.cb.
"""),
    (4, 4, """
.gef.
gffed
geddc
edccb
.bbc.
"""),
    (3, 3, """
...g...
...f...
..fff..
gfffffg
..fff..
...f...
...g...
"""),
    (4, 5, """
..f...
.....g
g.....
...x..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.birth=2.33-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(v.j==0?.08:.56);"
    "v.d=v.j==0?1.5:1.54;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=0;"
    "v.y=v.j==0?.26:.31+.92*v.e;"
    "v.z=v.j==0?0:.075;"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.13?0:(v.u<.25?1:(v.u<.33?2:(v.u<.77?3:(v.u<.84?2:(v.u<.91?1:4)))))):(v.u<.14?5:(v.u<.74?6:(v.u<.89?7:8)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1:.9):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pearl_tide",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pearl_tide"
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
                "max_lifetime": "2.33-v.emitter_age"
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
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 126,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
                    ]
                }
            }
        }
    }
}
