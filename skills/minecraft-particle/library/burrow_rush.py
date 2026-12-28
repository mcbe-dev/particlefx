"""땅속 돌진 · 들쑥날쑥한 흙더미가 앞쪽으로 빠르게 움직입니다. 솟구친 흙덩이가 길 양옆으로 뒤집히고 가운데 좁은 흙길이 드러납니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 4.59, 'height': 3.85, 'focus_z': 1.15, 'body': False, 'floor': 0, 'every': 2.827}
SECONDS = 5.654
COLORS = {'k': '261e26', 'a': '513327', 'b': '8a502d', 'c': 'bb7141', 'd': 'df9e5b', 'e': 'ffd595', 'f': 'fff3ce', 'g': '486631', 'x': 'aabe41'}
TILES = [
    (1, 4, """
..x.gg..g.
.xggggxgg.
ddceddccca
ccccaacbba
"""),
    (2, 4, """
.gxdcdg.
cddbccca
babccbbc
abaaaakb
"""),
    (2, 4, """
.dc..gg.
..cab.g.
.b...a..
"""),
    (1, 5, """
c....a.g.
..g...c..
"""),
    (2, 5, """
.a....g.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.707-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,17);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.129+.157*v.i);"
    "v.d=1.049+.133*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.throw=Math.clamp((v.u-.171)/.711,0,1);"
    "v.x=v.hand*(.155+.866*v.throw)+.193*Math.cos(41*v.i);"
    "v.y=.173+(.314+.289*v.q)*v.s;"
    "v.z=-.712+.381*v.i+.179*v.u;"
    "v.turn=v.hand*156*v.throw;"
    "v.frame=(v.u<0.218?0:(v.u<0.476?1:(v.u<0.741?2:(v.u<0.923?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.192+.31*v.s):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:burrow_rush",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/burrow_rush"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.923
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 54
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.707-v.emitter_age"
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
