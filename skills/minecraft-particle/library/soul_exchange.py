"""혼백 교환 · 어깨에서 솟은 검은 혼이 빠져나가는 동안 머리 위에서 내려온 맑은 혼이 가슴에 자리 잡습니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['glow', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.15}
SECONDS = 4.3
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff', 'g': '26ad93', 'x': '74f6bd', 'y': 'eaffc8'}
TILES = [
    (1, 2, """
.dcc.
ckka.
aka..
"""),
    (1, 3, """
.cbka
bkka.
"""),
    (1, 2, """
.yxx.
xxgg.
gg...
"""),
    (2, 3, """
.yx.
xg.
"""),
    (3, 3, """
a
"""),
    (3, 3, """
g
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
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.15+.124*v.i);"
    "v.d=1.13;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.09+.51*v.s);"
    "v.y=v.hand>0?1.08+1.29*v.e:2.37-1.23*v.e;"
    "v.z=.28+.13*v.sa*v.s;"
    "v.turn=v.hand*(27-76*v.e);"
    "v.frame=v.hand>0?(v.u<.31?0:(v.u<.68?1:4)):(v.u<.46?2:(v.u<.73?3:5));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.19-.13*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:soul_exchange",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/soul_exchange"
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
                    "texture_height": 48,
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
