"""산호 복원 · 하얀 뼈대에 붉은 물이 오르고 가지 끝에서 새 산호가 뻗습니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.22}
SECONDS = 6.44
COLORS = {'k': '371d34', 'a': '662649', 'b': 'a93b59', 'c': 'd55870', 'd': 'e87f92', 'e': 'f8b5b1', 'f': 'fff8e0', 'g': '8a8f9b', 'x': 'c7c8be', 'y': 'f7f5df'}
TILES = [
    (3, 8, """
.yx...
..xxg.
..xg..
"""),
    (3, 6, """
y.....
xg..y.
.x..xg
.xxxg.
..gg..
"""),
    (3, 5, """
y..y..
xg.xg.
.x..xy
.xg..x
.cxxg.
..ba..
"""),
    (2, 4, """
..y...y.
d.x..xg.
cb.d.cx.
.cd.cbb.
.bdbba..
..cb....
..ba....
"""),
    (1, 4, """
..e....e..
d.c..e.c..
cb.d.cbcd.
.cd.cbb.c.
.bdbba.bc.
..cb..aa..
..ba......
"""),
    (2, 8, """
.e..c..
....b..
.c..a..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=3.1-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.098*v.j);"
    "v.d=2.11+.11*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=(.24+.63*v.r)*Math.cos(v.a);"
    "v.y=.014+0.3125*(.9+.44*v.q);"
    "v.z=(.24+.63*v.r)*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.1?0:(v.u<0.24?1:(v.u<0.44?2:(v.u<0.56?3:(v.u<0.9?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.9+.44*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:coral_nurse",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/coral_nurse"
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
                "max_lifetime": "3.1-v.emitter_age"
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
                    "texture_height": 72,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
