"""검게 시드는 심장 · 붉은 심장의 한쪽 끝에서 시작한 검은 반점이 맥박을 따라 번집니다. 마지막 붉은 틈이 닫히면 아래부터 잘게 부스러져 두 줄의 재가 떨어집니다."""
# Spawn at the impact. PREVIEW.floor only raises the demonstration above ground.
from pixels import sprite, strip

TAGS = ['icon', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.062, 'every': 2.482}
SECONDS = 4.964
COLORS = {'k': '2d1435', 'a': '58194a', 'b': '8d2156', 'c': 'c63163', 'd': 'f96977', 'e': 'ffafb2', 'f': 'ffece5', 'g': '171624', 'x': '443859', 'y': '8e7198', 'z': 'cca8c7', 'w': 'ebe0c9'}
TILES = [
    (1, 3, """
..cddc...ccc..
.deffed.ddecc.
cefeddddeeddcb
cdeddccddddcbb
bdcdcccdcccba.
.bcccdcccbba..
..abcccbbaa...
...abbbbaa....
....abbaa.....
.....aa.......
"""),
    (1, 3, """
..cddc...cxx..
.defedc.dyxyx.
cefeddccdyxxgg
cdedcdcdxyxxgg
bdcdcccdyxxgg.
.bcccdcxxggg..
..abccbxggg...
...abbbbgg....
....abbaa.....
.....aa.......
"""),
    (1, 3, """
..cdc....yyy..
.cffecc.yyxxx.
cfedcdxzyxxxgg
cdccegyyxxxggg
bcdcxxyxxxxgg.
.bcxxxyxxggg..
..axyxxxggg...
...axxxggg....
....xxggg.....
.....gg.......
"""),
    (1, 3, """
..yyy....yyy..
.yzwyyx.yyxxx.
yzzyxxxxzyxxgg
yxyxxxcxxxxggg
gxyxxxdcxxxgg.
.gxxyxcxxggg..
..gxyxxxggg...
...gxxxggg....
....gxggg.....
.....gg.......
"""),
    (1, 4, """
..yyy....yyy..
.yzwyyx.yyxxx.
yzzyxxxxzyxxgg
yxyxxxxxxxxggg
gxyxgggxxxggg.
.gxgx...xggg..
..g..xx.g.....
...x.g...g....
"""),
    (2, 6, """
..yz....yx..
.zyy.g..xxg.
xy.g...g..gg
g...gg..gg..
"""),
    (5, 6, """
..zyxg
.yxggg
gx.ggg
"""),
    (5, 7, """
.zy..g
..gyg.
"""),
    (4, 7, """
.g...y.
"""),
    (5, 7, """
x....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.birth=2.362-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*10-.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.row=Math.max(0,Math.floor((v.j-1)/2));"
    "v.time=v.t-(v.j==0?.128:1.274+.094*v.row);"
    "v.d=v.j==0?1.949:.534+.112*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.beat=Math.abs(Math.sin(520*v.u))*(1-v.u);"
    "v.x=v.j==0?0:v.hand*(.085+.069*v.row+.207*v.s);"
    "v.y=(v.j==0?.197+.053*v.beat:.022+.063*v.row-.769*v.u*v.u);"
    "v.z=v.j==0?-.46:-.528+.146*v.hand*v.s;"
    "v.turn=v.j==0?0:v.hand*(31+119*v.u);"
    "v.frame=v.j==0?(v.u<.193?0:(v.u<.327?1:(v.u<.479?2:(v.u<.626?3:(v.u<.764?4:(v.u<.873?5:8)))))):(v.u<.317?6:(v.u<.51?7:(v.u<.78?8:9)));"
    "v.flip=v.j==0?1:v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1.132+.239*v.beat:1.118+.173*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:blight_heart",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/blight_heart"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.943
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 30,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.362-v.emitter_age"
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
                    "0.5*v.size",
                    "0.5*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 16,
                    "texture_height": 160,
                    "uv": [
                        "v.flip<0?16:0",
                        "16*v.frame"
                    ],
                    "uv_size": [
                        "16*v.flip",
                        16
                    ]
                }
            }
        }
    }
}
