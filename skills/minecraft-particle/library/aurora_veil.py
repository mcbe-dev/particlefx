"""극광 장막 · 하늘에 초록색 빛이 늘어져 보랏빛 끝자락을 남기고 물결처럼 걷힙니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.63}
SECONDS = 7.26
COLORS = {'k': '173240', 'a': '175866', 'b': '218e8d', 'c': '32b391', 'd': '6fdcaa', 'e': 'c1f9ce', 'f': 'f7ffe4', 'g': '8257b2', 'x': '554090'}
TILES = [
    (4, 4, """
.c.
cec
.cb.
"""),
    (4, 3, """
.g.
.a.
bc.
ccd
dee
"""),
    (4, 2, """
.x.
gg.
.b.
cc.
cd.
dee
efd
"""),
    (4, 1, """
x..
.g.
.g.
.b.
.c.
.c.
ccd
ced
dfe
"""),
    (4, 4, """
.g..
..b.
.dd.
dc..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=3.51-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,12);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.077*v.j);"
    "v.d=2.09+.16*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=-1.4+.23*v.j;"
    "v.y=1.91+.25*Math.sin(413*v.u+31*v.j);"
    "v.z=.41*Math.sin(35*v.j+330*v.u);"
    "v.turn=6+13*Math.sin(19*v.j+293*v.u);"
    "v.frame=v.u<.09?0:(v.u<.22?1:(v.u<.8?2+Math.mod(Math.floor(6*v.u+v.q),2):4));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.43):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:aurora_veil",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/aurora_veil"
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
                "max_lifetime": "3.51-v.emitter_age"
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
