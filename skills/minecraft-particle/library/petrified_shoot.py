"""싹의 석화 · 바닥의 새싹이 뿌리부터 회색 돌로 굳어 잎이 갈라지고 마디가 부서집니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.91}
SECONDS = 5.82
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6', 'g': '56566f', 'x': '8890a7', 'y': 'b9b8cd'}
TILES = [
    (2, 6, """
d..d.
bcdbb
..a..
"""),
    (1, 5, """
cc...dd
.bc.dc.
..bba..
...a...
"""),
    (1, 5, """
cc...dd
.bc.dx.
..bxg..
...g...
"""),
    (1, 5, """
yy...xy
.gx.xg.
..gxg..
...g...
"""),
    (1, 5, """
y....x.
.g...g.
..y.g..
...g...
"""),
    (1, 7, """
..x..g.
.g....y
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.79-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.114*v.j);"
    "v.d=1.72+.17*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.91*Math.cos(v.a);"
    "v.y=.014+0.25*(.94+.54*v.q);"
    "v.z=.63*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.1?0:(v.u<0.27?1:(v.u<0.43?2:(v.u<0.71?3:(v.u<0.87?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.94+.54*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:petrified_shoot",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/petrified_shoot"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.79-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
