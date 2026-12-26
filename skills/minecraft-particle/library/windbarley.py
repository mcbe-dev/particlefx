"""보리 물결 · 들판에 바람이 불면 보리 이삭이 왼쪽부터 차례로 눕고 반동으로 살짝 일어섭니다."""
from pixels import sprite, strip

TAGS = ['drift', 'structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.8}
SECONDS = 5.6
COLORS = {'k': '4c4423', 'a': '837328', 'b': 'a89a2d', 'c': 'dbaf36', 'd': 'f9d458', 'e': 'fff6a3'}
TILES = [
    (4, 8, """
..b.
.ab.
.a..
"""),
    (3, 6, """
..d..
.dc..
..a.b
b.aa.
.ak..
"""),
    (3, 3, """
..e..
.ed.d
..dc.
.ed..
..b.b
c.bba
.aab.
..a..
"""),
    (3, 3, """
..e...
.ed.d.
..dc..
.ed...
..b..b
c.bba.
.aab..
..a...
"""),
    (2, 4, """
....de.
...eed.
...bc..
..ac..b
.ababba
..aab..
..a....
"""),
    (1, 5, """
......ede
.....edc.
....bdd..
...ab..b.
..aabbb..
..aa.....
"""),
    (1, 7, """
.....e..d.
...d......
..a..b....
..a.......
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.68-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.075*v.j);"
    "v.d=1.4+.08*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=-1.34+.197*v.j;"
    "v.y=.014+0.3125*(.97+.43*v.r);"
    "v.z=.77*Math.cos(v.a);"
    "v.turn=0;"
    "v.frame=v.u<.09?0:(v.u<.16?1:(v.u<.28?2:(v.u<.39?4:(v.u<.56?5:(v.u<.7?4:(v.u<.87?3:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.97+.43*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:windbarley",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/windbarley"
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
                "max_lifetime": "2.68-v.emitter_age"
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
                    "texture_height": 84,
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
