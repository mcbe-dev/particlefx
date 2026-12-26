"""가시탄 파열 · 앞쪽 탄착점에서 독초 씨앗이 튀어 가시를 펼쳤다가 각자 다른 궤적으로 곤두박질칩니다."""
from pixels import sprite, strip

TAGS = ['burst', 'creature']
PREVIEW = {'width': 5.35, 'height': 3.85, 'focus_z': 1.54, 'body': True, 'floor': 0, 'every': 1.32}
SECONDS = 2.64
COLORS = {'k': '202435', 'a': '41502b', 'b': '54873a', 'c': '8cbf40', 'd': 'dce860', 'e': 'fff1a8', 'f': 'fffff5', 'g': 'ffa1b1', 'x': 'b6336b'}
TILES = [
    (3, 3, """
.de.
dccb
.bb.
"""),
    (2, 2, """
..d..
.dgb.
dgxxb
.cxba
..a..
"""),
    (1, 1, """
...e...
d..dc.d
.edgbc.
.cgxxd.
.bcxac.
.baa.ab
b..b...
"""),
    (2, 2, """
..e..
d.d.b
.gbx.
.xba.
b..a.
"""),
    (2, 3, """
d....
.gb..
..a.b
"""),
    (4, 4, """
.b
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
    "v.time=v.t-(0);"
    "v.d=.62+.38*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(.36+.88*v.q)*v.e*v.sa;"
    "v.y=1.05+.65*v.s*v.r-.92*v.u*v.u;"
    "v.z=2.37+.87*v.ca*v.e;"
    "v.turn=v.sa*(42+210*v.u);"
    "v.frame=(v.u<0.06?0:(v.u<0.19?1:(v.u<0.63?2:(v.u<0.77?3:(v.u<0.9?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.74+.31*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:barb_bloom",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/barb_bloom"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.673
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 13
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.18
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
