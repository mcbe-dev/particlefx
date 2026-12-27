"""거미줄 통과 · 양쪽 팔에 걸린 흰 줄이 길게 당겨지다가 가운데부터 툭 끊어져 소매 뒤로 말려 올라갑니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.13}
SECONDS = 4.26
COLORS = {'k': '22222f', 'a': '3c4055', 'b': '595d75', 'c': '7c8298', 'd': 'a4acc0', 'e': 'c8d2e1', 'f': 'f3f8fe'}
TILES = [
    (1, 3, """
eddde
.a...
"""),
    (1, 3, """
e..d.e
.ccbe.
"""),
    (1, 2, """
e....d
.b.e.c
..cb..
"""),
    (1, 3, """
..e..d
c...b.
"""),
    (1, 3, """
e..b.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.01-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.136*v.i);"
    "v.d=1.46+.06*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.stretch=Math.clamp(v.u/.56,0,1);"
    "v.spring=Math.clamp((v.u-.57)/.43,0,1);"
    "v.x=v.hand*(.31+.31*v.stretch+.084*v.spring);"
    "v.y=.79+.18*v.i-.071*v.stretch+.211*v.spring;"
    "v.z=.186-.58*v.stretch-.23*v.spring;"
    "v.turn=v.hand*(19+49*v.stretch+119*v.spring);"
    "v.frame=(v.u<0.17?0:(v.u<0.39?1:(v.u<0.57?2:(v.u<0.77?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.91+.16*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:web_pass",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/web_pass"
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
                "max_lifetime": "2.01-v.emitter_age"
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
                    "texture_height": 40,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
