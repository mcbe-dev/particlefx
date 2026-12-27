"""곰팡이 침식 · 벽에 얼룩처럼 붙은 녹색 균사가 위로 퍼집니다. 둥근 갓이 돋아나며 벽돌을 덮습니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.69}
SECONDS = 5.38
COLORS = {'k': '19242a', 'a': '284339', 'b': '507343', 'c': '779550', 'd': 'abc457', 'e': 'deea91', 'f': 'fffacc'}
TILES = [
    (1, 3, """
.bc...c
dbcbba.
.a..a..
"""),
    (1, 3, """
.d..db.
cdbabd.
.bbadab
"""),
    (2, 3, """
.dede.
dddeeb
bbbaac
.aaab.
"""),
    (2, 4, """
.c...a
b..c.a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.57-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.119+.091*v.j);"
    "v.d=1.58+.097*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=(Math.mod(v.j,3)-1)*.397+.137*Math.cos(v.a);"
    "v.y=.163+.371*Math.floor(v.j/3);"
    "v.z=-0.084;"
    "v.turn=0;"
    "v.frame=(v.u<0.13?0:(v.u<0.34?1:(v.u<0.79?2:3)));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.28):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mold_devour",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mold_devour"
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
                "max_lifetime": "2.57-v.emitter_age"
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
                    "texture_height": 40,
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
