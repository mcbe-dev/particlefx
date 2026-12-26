"""말미잘 움츠리기 · 물결에 흔들리던 촉수가 가까운 쪽부터 움츠러들었다가 천천히 다시 뻗습니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.64}
SECONDS = 5.28
COLORS = {'k': '371d34', 'a': '662649', 'b': 'a93b59', 'c': 'd55870', 'd': 'e87f92', 'e': 'f8b5b1', 'f': 'fff8e0'}
TILES = [
    (1, 6, """
.d.d...e.
ce.c.e.d.
.cdccdbc.
..bbbab..
..aaaka..
"""),
    (2, 6, """
e..e.e..
.d.d.c.e
.cbbcdcd
..abbbc.
..aaaka.
"""),
    (2, 7, """
..d.ee..
.ccdcb..
..bbab..
..aaak..
"""),
    (2, 9, """
..bbb..
.aakka.
"""),
    (3, 10, """
.a..k.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.52-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.068*v.j);"
    "v.d=1.65+.14*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=(.24+.55*v.q)*Math.cos(v.a);"
    "v.y=.014+0.3125*(.85+.38*v.r);"
    "v.z=(.24+.55*v.q)*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.08?3:(v.u<0.16?2:(v.u<0.29?1:(v.u<0.42?0:(v.u<0.54?2:(v.u<0.69?3:(v.u<0.78?2:(v.u<0.91?1:4))))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.85+.38*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:anemone_shy",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/anemone_shy"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.52-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
