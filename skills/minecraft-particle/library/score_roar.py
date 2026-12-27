"""승부가 난 순간 · 발치 좌우에서 솟은 붉은빛과 푸른빛이 위로 꺾입니다. 정수리 뒤에서 만나면 붉은 띠가 끊기고 푸른 띠가 반대쪽까지 휘감습니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.447}
SECONDS = 4.894
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'g': 'f95652', 'x': 'a92b54'}
TILES = [
    (3, 3, """
.ded
dcc.
cb..
"""),
    (3, 3, """
.ggg
ggx.
xx..
"""),
    (2, 4, """
eeeddc
dccccb
"""),
    (2, 4, """
gggggx
ggxxxx
"""),
    (1, 4, """
g...x..
.x..g.x
"""),
    (1, 3, """
...eddd
edddddc
dccccb.
cbbb...
"""),
    (2, 4, """
e...d.
..c...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.307-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(v.j<8?.113+.138*v.i:1.197+.084*(v.j-8));"
    "v.d=v.j<8?1.014:.679;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=49+131*v.u;"
    "v.x=v.j<8?v.hand*.713*Math.sin(v.r):-.907*v.e;"
    "v.y=v.j<8?.139+1.991*v.e:2.132-.834*v.u*v.u;"
    "v.z=-0.131;"
    "v.turn=v.j<8?v.hand*(82-103*v.u):43*v.u;"
    "v.frame=v.j<8?(v.u<.39?Math.mod(v.j,2):v.u<.76?2+Math.mod(v.j,2):v.hand<0?4:6):v.u<.78?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.083):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:score_roar",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/score_roar"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.307-v.emitter_age"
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
                    "texture_height": 70,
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
