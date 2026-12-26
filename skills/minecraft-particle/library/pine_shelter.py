"""솔숲 경계 · 두 줄로 솟은 어린 소나무가 숲길의 경계를 표시한 뒤 꼭대기부터 차례로 사라집니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 5.44, 'height': 3.85, 'focus_z': 1.56, 'body': True, 'floor': 0, 'every': 3.37}
SECONDS = 6.74
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6', 'g': '714423', 'x': 'aa6d41'}
TILES = [
    (2, 10, """
bccbbbbaa
...xg....
...xg....
"""),
    (2, 7, """
.bccabaa.
..abbaa..
.ccdbaaa.
bccbbbbaa
...xg....
...xg....
"""),
    (2, 2, """
....e....
...cda...
..ccaab..
...bba...
..ccbaa..
.bccabaa.
..abbaa..
.ccdbaaa.
bccbbbbaa
...xg....
...xg....
"""),
    (3, 8, """
...c....
..bcab..
.cbccba.
bcbaaaba
...xg...
"""),
    (3, 11, """
...g....
...xg...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.birth=3.25-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.1+.161*v.i);"
    "v.d=2.03+.1*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*(.88+.14*v.q);"
    "v.y=.014+0.375*(.98+.33*v.r);"
    "v.z=.24+.53*v.i;"
    "v.turn=0;"
    "v.frame=(v.u<0.09?0:(v.u<0.19?1:(v.u<0.78?2:(v.u<0.92?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.98+.33*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pine_shelter",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pine_shelter"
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
                "max_lifetime": "3.25-v.emitter_age"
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
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 70,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
