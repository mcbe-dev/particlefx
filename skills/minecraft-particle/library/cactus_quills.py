"""선인장 가시 · 선인장을 건드린 자리에서 다발로 묶인 가시가 쪼개져 위아래로 날아갑니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.04}
SECONDS = 2.08
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6', 'g': 'a37545', 'x': 'e6c49b'}
TILES = [
    (1, 2, """
..d..
.dcc.
cabb.
.bab.
"""),
    (1, 1, """
.ff.x.
..fx..
.xfxx.
.bcdx.
.abb..
"""),
    (1, 1, """
.....f
....x.
...x..
..x...
.g....
g.....
"""),
    (2, 2, """
...x
..g.
.g..
"""),
    (2, 3, """
...g
..x.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09*v.particle_random_2);"
    "v.d=.59+.16*v.particle_random_3;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(.15+.86*v.e)*Math.cos(v.a);"
    "v.y=.92+.14*v.s+(.94*v.r-.44)*v.u;"
    "v.z=(.15+.86*v.e)*Math.sin(v.a);"
    "v.turn=-.3*v.a+52*v.u;"
    "v.frame=(v.u<0.08?0:(v.u<0.2?1:(v.u<0.64?2:(v.u<0.85?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.57+.31*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cactus_quills",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cactus_quills"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 16
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 0.92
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
                    "texture_height": 40,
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
