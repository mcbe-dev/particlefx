"""두 갈래 판결 · 두 손에서 나간 서로 다른 빛이 앞에서 크게 한 바퀴 돈 뒤 한쪽은 위로 다른 쪽은 아래로 내리꽂힙니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 6.24, 'height': 3.85, 'focus_z': 1.96, 'body': True, 'floor': 0, 'every': 2.41}
SECONDS = 4.82
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff', 'g': 'e99839', 'x': 'ffd14d', 'y': 'fff6c5', 'z': 'fffff2'}
TILES = [
    (1, 3, """
..eeed.
edcbbba
.ba....
"""),
    (2, 3, """
.eddc.
dc..cb
c...ba
"""),
    (3, 4, """
d..b
"""),
    (1, 3, """
....yy.
.yyxgg.
xgg....
"""),
    (2, 3, """
.yxgg.
xg..gg
g...g.
"""),
    (3, 4, """
y..g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.27-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.13+.11*v.i);"
    "v.d=1.14;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.turn=367*Math.min(1,v.u*1.56);"
    "v.dive=Math.max(0,(v.u-.64)/.36);"
    "v.x=v.hand*.71*Math.cos(v.turn)*(1-v.dive);"
    "v.y=1.37+v.hand*(.61*Math.sin(v.turn)-1.14*v.dive);"
    "v.z=1.16+2.71*v.e;"
    "v.turn=v.hand*v.turn;"
    "v.frame=(v.hand<0?0:3)+(v.u<.29?0:(v.u<.61?1:2));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.17):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:parallel_verdict",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/parallel_verdict"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.27-v.emitter_age"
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
                    "texture_height": 60,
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
