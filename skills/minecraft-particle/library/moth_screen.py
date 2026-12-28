"""밤나방 장막 · 두 손 사이에서 나방 떼가 부채꼴로 날아오르다가 양옆으로 길을 엽니다."""
from pixels import sprite, strip

TAGS = ['creature', 'drift']
PREVIEW = {'width': 5.55, 'height': 3.85, 'focus_z': 1.63, 'body': True, 'floor': 0, 'every': 2.26}
SECONDS = 4.52
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff', 'g': 'c94d67', 'x': 'fd8180'}
TILES = [
    (1, 4, """
.d.....d
dgc...cgd
.dbcacbd.
..ba.ab..
"""),
    (2, 4, """
..cg.gc.
.gbcacbg
.daakadd
..b.a.b
"""),
    (1, 4, """
.d.....d
.b..k..b
dgcakacgd
.bba.abb.
"""),
    (3, 5, """
.d...b
b..a..
"""),
    (4, 5, """
c..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.12-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,12);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.13+.064*v.j);"
    "v.d=1.03;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.13+1.31*v.e*v.q+.36*v.u);"
    "v.y=1.01+.73*v.e+.23*Math.sin(611*v.u+45*v.j);"
    "v.z=1.26+1.73*v.e;"
    "v.turn=19*v.sa*v.s;"
    "v.frame=v.u<.71?Math.mod(Math.floor(v.u*19),3):(v.u<.88?3:4);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:moth_screen",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/moth_screen"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.673
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 39
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.12-v.emitter_age"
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
                    "texture_height": 60,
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
