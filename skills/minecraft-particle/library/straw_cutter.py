"""풀베기 · 낫이 지나간 쪽으로 풀잎의 윗부분이 잘려 날아가고 밑동이 드러납니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.91}
SECONDS = 3.82
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6'}
TILES = [
    (2, 1, """
.d..
.c.c
dbca
baab
aba.
"""),
    (1, 1, """
...d.c
.d.c.b
.c.bab
..aak.
..ak..
"""),
    (1, 1, """
.....e
.c..c.
..da..
......
..bb..
..aa..
"""),
    (1, 2, """
..e..
.cd.c
..ba.
"""),
    (2, 3, """
.c..
.ab.
"""),
    (1, 3, """
.b..d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.79-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.067*v.j);"
    "v.d=.71+.16*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.arc=4*v.u*(1-v.u);"
    "v.cut=Math.clamp((v.u-.29)*2,0,1);"
    "v.x=-1.2+.19*v.j+.54*v.cut;"
    "v.y=.16+(.34+.21*v.q)*v.arc*v.cut*1.83;"
    "v.z=.48*Math.sin(v.a);"
    "v.turn=-135*v.cut;"
    "v.frame=(v.u<0.13?0:(v.u<0.29?1:(v.u<0.4?2:(v.u<0.75?3:(v.u<0.91?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:straw_cutter",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/straw_cutter"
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
                "max_lifetime": "1.79-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
