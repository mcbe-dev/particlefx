"""세 칸 당첨 · 머리 위의 작은 세 칸이 서로 다른 속도로 돌다가 왼쪽부터 차례로 같은 금별에 멈춥니다."""
from pixels import sprite, strip

TAGS = ['icon', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.45}
SECONDS = 4.9
COLORS = {'a': '77391f', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': '338e9a', 'x': '77eac7', 'y': 'b43b68', 'z': 'f88b88'}
TILES = [
    (1, 1, """
..x..
.xgg.
xgexg
.gxg.
..g..
"""),
    (1, 1, """
.z.z.
zzyzy
zyyyy
.yyy.
..y..
"""),
    (1, 2, """
.xxx.
ggggg
.aaa.
"""),
    (1, 1, """
..e..
..e..
fedee
.dcd.
.d.d.
"""),
    (1, 1, """
..f..
.efe.
fefff
.eee.
.e.e.
"""),
    (1, 3, """
e...d
..c..
"""),
    (3, 3, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.31-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0.157);"
    "v.d=1.91;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.stop=.47+.308*v.j;"
    "v.x=.395*(1-v.j);"
    "v.y=2.137+(v.time<v.stop?.107*Math.sin(v.time*(1080+137*v.j)):.059*Math.sin(180*Math.clamp((v.time-1.21)*3.21,0,1)));"
    "v.z=0.035;"
    "v.turn=0;"
    "v.frame=v.time<v.stop?Math.mod(Math.floor(Math.max(0,v.time)*(10+3*v.j)+v.j),3):v.time<1.26?3:v.time<1.54?4:v.u<.91?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.06):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lucky_reels",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/lucky_reels"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.31-v.emitter_age"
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
                    "0.25*v.size",
                    "0.25*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 56,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            }
        }
    }
}
