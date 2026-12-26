"""유리밭 경고 · 발을 내딛기 직전 바닥의 날카로운 유리 끝들이 가까운 쪽부터 차례로 반짝입니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 4.37, 'height': 3.85, 'focus_z': 1.04, 'body': True, 'floor': 0, 'every': 2.49}
SECONDS = 4.98
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 5, """
.bc.
baa.
"""),
    (1, 3, """
..ed..
..cb.c
.ddbac
cbaaba
"""),
    (1, 3, """
..f...
..ef.d
.ffbde
cbaaba
"""),
    (1, 3, """
..d...
..cb.b
.cbb.a
baaaab
"""),
    (1, 6, """
.a..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.37-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.1+.178*v.i);"
    "v.d=1.17+.15*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*(.15+.42*v.q);"
    "v.y=.014+0.1875*(.88+.38*v.q);"
    "v.z=.53+.391*v.i;"
    "v.turn=0;"
    "v.frame=(v.u<0.16?0:(v.u<0.31?1:(v.u<0.49?2:(v.u<0.86?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.88+.38*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hidden_shards",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hidden_shards"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.37-v.emitter_age"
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
            }
        }
    }
}
