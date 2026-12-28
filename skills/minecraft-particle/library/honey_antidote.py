"""꿀 한 모금의 해독 · 목에서 내려온 금빛 꿀방울이 가슴 양쪽의 보랏빛 독을 감쌉니다. 갇힌 독이 작게 오그라들면 벌집 모양 테두리에서 연둣빛 십자가가 떠오릅니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.593}
SECONDS = 5.186
COLORS = {'k': '331f2d', 'a': '683b31', 'b': '965938', 'c': 'c78a4d', 'd': 'eba85b', 'e': 'ffde82', 'f': 'fff8c9', 'g': '9327a2', 'x': 'df79e9', 'y': 'a2e654', 'z': 'e0ff90', 'w': '65287c'}
TILES = [
    (3, 3, """
.xg...
xggg.g
gxwwgg
.gwwg.
..gg..
"""),
    (3, 3, """
...e..
..eed.
.fdcdb
.edcc.
..cb..
"""),
    (1, 3, """
...eed...
..edgdba.
.cdggggbc
.bdwxgadc
..bcgcca.
...abb...
"""),
    (1, 3, """
..efedd..
.ed...db.
.c..x..bb
.d.gwg.cb
.b..g..ba
..ccbba..
"""),
    (1, 3, """
..edec.
.ed.z.cb
db.zzz.bc
c.zyyyz.c
.b.zy.c.
..baa...
"""),
    (3, 3, """
..zz..
..zy..
zzfzzy
yyzyyy
..yy..
..yg..
"""),
    (3, 4, """
..z..e
y..z..
...yz.
"""),
    (3, 5, """
.z...y
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.473-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*10-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.239+.21*v.i);"
    "v.d=2.027-.126*v.i;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.side=1-2*Math.mod(v.i,2);"
    "v.row=Math.floor(v.i/2);"
    "v.slide=Math.clamp((v.u-.014)/.269,0,1);"
    "v.touch=v.hand>0?1:v.slide;"
    "v.purge=Math.clamp((v.u-.304)/.292,0,1);"
    "v.rise=Math.clamp((v.u-.603)/.363,0,1);"
    "v.x=v.side*(.228+.195*v.touch+.147*v.rise);"
    "v.y=1.212-.123*v.row+.196*(1-v.touch)+.611*v.rise;"
    "v.z=.353+.063*v.row-.298*v.rise;"
    "v.turn=v.hand>0?6*Math.sin(v.a+171*v.u):v.side*28*(1-v.slide);"
    "v.frame=v.hand>0?(v.slide<.927?0:(v.purge<.334?2:(v.purge<.724?3:(v.rise<.176?4:(v.rise<.601?5:(v.u<.896?6:7)))))):1;"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.hand>0?1.157-.292*v.rise:.974*(1-Math.clamp((v.u-.212)/.089,0,1))):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:honey_antidote",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/honey_antidote"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.843
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 30,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.473-v.emitter_age"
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
