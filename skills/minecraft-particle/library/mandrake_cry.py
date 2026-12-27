"""맨드레이크의 비명 · 땅에서 뽑힌 맨드레이크가 입을 크게 벌립니다. 귀를 찌르는 울음이 양쪽으로 두 번 울려 퍼집니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.76}
SECONDS = 5.52
COLORS = {'k': '331f2d', 'a': '683b31', 'b': '965938', 'c': 'c78a4d', 'd': 'eba85b', 'e': 'ffde82', 'f': 'fff8c9', 'g': '549c31', 'x': 'b8e34a', 'y': 'fff6d1'}
TILES = [
    (1, 4, """
.xx.....x
..gg..xg.
...gggg..
...ddd...
"""),
    (1, 2, """
.xx.....x
..gg..xg.
...gggg..
..eefee..
.dekeekd.
..edddd..
..c...b..
"""),
    (1, 2, """
.xx.....x
..gg..xg.
...gggg..
..eefee..
.dekeekd.
.ddkkkdd.
..dkkkd..
.cbc..cb.
"""),
    (2, 2, """
..yy..y
..y..yy
.y..yy.
y..yy..
.y..yy.
..y..yy
..yy..y
"""),
    (3, 5, """
.y..y.
...yy.
"""),
    (2, 5, """
y....y.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.64-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j==0?.117:.531+.177*v.j);"
    "v.d=v.j==0?2.29:.97;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.arc=4*v.u*(1-v.u);"
    "v.lift=Math.clamp((v.t-.441)/.416,0,1);"
    "v.x=v.j==0?.042*Math.sin(1176*v.t):v.hand*(.52+1.01*v.e);"
    "v.y=.233+.879*v.lift+.156*v.arc;"
    "v.z=-0.306;"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.181?0:(v.u<.33||v.u>.72?1:2)):(v.u<.58?3:(v.u<.85?4:5));"
    "v.flip=v.j==0?1:v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1.81:1.41):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mandrake_cry",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mandrake_cry"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.273
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.64-v.emitter_age"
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
            }
        }
    }
}
