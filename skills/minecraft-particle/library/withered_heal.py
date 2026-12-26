"""치유 봉쇄 · 몸 양옆에 하나씩 떠오른 붉은 하트가 잿빛으로 굳어 부서집니다."""
from pixels import sprite, strip

TAGS = ['icon', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.1}
SECONDS = 4.2
COLORS = {'k': '27273d', 'a': '6f1934', 'b': 'a32134', 'c': 'db3340', 'd': 'f65051', 'e': 'ff8d75', 'f': 'fff4dc', 'g': 'd6d3ce', 'x': '454560', 'y': '696680', 'z': '9791aa'}
TILES = [
    (3, 4, """
.f.d.
ddddd
.ccb.
..b..
"""),
    (1, 2, """
.aa...aa.
affbaabba
afedddddb
addcdcccb
.acccccb.
..abbcb..
...abb...
....a....
"""),
    (1, 2, """
.kk...aa.
kggxkabba
kggzddddb
kzzcdcccb
.kcccccb.
..abbcb..
...abb...
....a....
"""),
    (1, 2, """
.kk...kk.
kggxkkxxa
kggzzzzdb
kzzyzyccb
.kyyyccb.
..kxbcb..
...abb...
....a....
"""),
    (1, 2, """
.kk...kk.
kggxkkxxk
kggzzzzzx
kzzyzyyyx
.kyyyyyx.
..kxxyx..
...kxx...
....k....
"""),
    (2, 3, """
.gg..gy.
gyy..yk.
zzz.kyx.
xy..kk..
...y....
...x....
"""),
    (2, 4, """
.x....y
.....x.
..y....
...x...
"""),
    (3, 5, """
...x..
.y....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=1.96-v.particle_lifetime;"
    "v.j=v.birth<.235?0:1;"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.17+.16*v.j);"
    "v.d=1.04;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.drop=Math.max(0,(v.u-.64)/.36);"
    "v.x=v.hand*(.59+.11*v.e);"
    "v.y=.58+.66*v.e-.41*v.drop*v.drop;"
    "v.z=.22;"
    "v.turn=v.hand*(21*v.drop);"
    "v.frame=v.u<.08?0:(v.u<.29?1:(v.u<.385?2:(v.u<.47?3:(v.u<.64?4:(v.u<.78?5:(v.u<.92?6:7))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.79):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:withered_heal",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/withered_heal"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.39
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 8,
                "max_particles": 2
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.96-v.emitter_age"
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
