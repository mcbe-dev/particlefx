"""방폭문 돌풍 · 문틈에 고여 있던 먼지 두 줄이 갑자기 터집니다. 몸에 부딪힌 먼지가 어깨를 지나 등 뒤로 빠집니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.66, 'body': True, 'floor': 0, 'every': 2.16}
SECONDS = 4.32
COLORS = {'k': '34303a', 'a': '514852', 'b': '6d666a', 'c': '8d8379', 'd': 'b0a38d', 'e': 'cfc3ae', 'f': 'efe4ce'}
TILES = [
    (1, 4, """
....cd.
.babbba
"""),
    (1, 3, """
..deeed.
cdecdedb
dcbbaacb
"""),
    (1, 3, """
.eee..dc
cdb..ccc
.cab..ba
"""),
    (1, 4, """
c..d..a.
.a....b.
"""),
    (2, 4, """
d...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.04-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.123+.126*v.i);"
    "v.d=1.14+.09*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.push=Math.clamp((v.u-.08)/.24,0,1);"
    "v.x=v.hand*(.109+.56*v.push);"
    "v.y=.197+.181*v.i+.163*v.s;"
    "v.z=1.34-2.27*v.e;"
    "v.turn=v.hand*39*v.u;"
    "v.frame=(v.u<0.1?0:(v.u<0.31?1:(v.u<0.54?2:(v.u<0.81?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.91+.34*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:blast_door",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/blast_door"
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
                "max_lifetime": "2.04-v.emitter_age"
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
                    "texture_height": 50,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
