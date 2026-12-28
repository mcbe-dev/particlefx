"""벚꽃 등불 행렬 · 양손에서 오른 벚꽃등이 어깨 옆을 돌아 머리 위에서 환해집니다. 가운데 매듭이 풀리자 활짝 핀 꽃송이가 바람을 타고 흩어집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 3.574}
SECONDS = 7.148
COLORS = {'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'f': 'fffbf4', 'g': '75534d', 'x': 'ffc841'}
TILES = [
    (3, 3, """
..gg..
.dbbc.
dcbbbc
.cccb.
..gg..
"""),
    (2, 1, """
..ggg..
.gbbbg.
bcddccb
bcbbccb
bcddccb
.bccbb.
..ggg..
...x..
...b...
"""),
    (2, 1, """
..ggg..
.gxxdg.
cdeeedc
ccddcdc
cdeeedc
.bcddb.
..ggg..
...x..
...b...
"""),
    (2, 1, """
..ggg..
.gxexg.
ddefeed
ceefeed
ddefeed
.cxxxc.
..ggg..
...x..
...b...
"""),
    (1, 2, """
..cb.cb..
.cdddec.
.ceeddcb
bdexeecb
.dedded.
.cdecdc.
..cb.bc.
"""),
    (2, 3, """
..dd.c..
.de..dc
cd....b
.e...d.
.b..c..
"""),
    (4, 4, """
.cd.
cedb
.bb.
"""),
    (4, 5, """
.e.c
..b.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=3.434-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*10-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<4?.211+.128*Math.mod(v.j,2)+.397*v.i:1.438+.147*(v.j-4));"
    "v.d=v.j<4?2.052:1.016;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.r=Math.clamp(v.u*1.474,0,1);"
    "v.b=Math.mod(v.i,2);"
    "v.k=Math.clamp((v.u-.679)*3.062,0,1);"
    "v.x=v.j<4?v.hand*(.394+.388*Math.sin(181*v.r)+.29*v.b+.278*v.k):v.hand*(.38+.227*v.b+.578*v.u)+.294*Math.sin(v.a+315*v.u);"
    "v.y=v.j<4?.863+1.588*v.r-.312*v.b+.305*v.k:2.435-.228*v.b-.983*v.u*v.u;"
    "v.z=v.j<4?.018-.416*Math.sin(178*v.r):-.153-.457*v.q;"
    "v.turn=v.j<4?v.hand*(12*Math.sin(573*v.u)+46*v.k):v.a+217*v.u;"
    "v.frame=v.j<4?(v.u<.112?0:v.u<.367?1:v.u<.526?2:v.u<.653?3:v.u<.803?4:5):v.u<.627?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<4?1.013+.164*v.s:.641+.211*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sakura_lanterns",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sakura_lanterns"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.025
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 30,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "3.434-v.emitter_age"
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
