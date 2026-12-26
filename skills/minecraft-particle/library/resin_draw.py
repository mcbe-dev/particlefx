"""수액 채취 · 나무를 긁은 곳에 호박색 수액이 맺혀 가느다란 실처럼 늘어지다 끊어집니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.29}
SECONDS = 4.58
COLORS = {'k': '2a1d24', 'a': '543322', 'b': '835428', 'c': 'b7833e', 'd': 'e1b54d', 'e': 'f8dd86', 'f': 'fffad2', 'g': 'fca43e', 'x': 'f7c63f', 'y': 'ee721a'}
TILES = [
    (3, 4, """
.fe.
.gc.
"""),
    (3, 3, """
.ef.
gdg.
.yb.
"""),
    (2, 2, """
..e..
..d..
.fgy.
.ggc.
..b..
"""),
    (2, 1, """
..c..
..c..
..g..
..g..
..g..
.fec.
.ggc.
..b..
"""),
    (3, 3, """
.e.
fdg
gyc
.b.
"""),
    (2, 4, """
.g..c
cbbba.
"""),
    (2, 4, """
.a..g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.17-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.135*v.j);"
    "v.d=1.08+.21*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.fall=Math.clamp((v.u-.62)/.21,0,1);"
    "v.stretch=Math.clamp((v.u-.23)/.36,0,1)*(1-v.fall);"
    "v.x=v.hand*(.13+.24*v.i);"
    "v.y=.09+(1+.27*v.r)*(1-v.fall*v.fall)-.13*v.stretch;"
    "v.z=.09*Math.cos(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.12?0:(v.u<0.25?1:(v.u<0.39?2:(v.u<0.62?3:(v.u<0.83?4:(v.u<0.94?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.93):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:resin_draw",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/resin_draw"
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
                "max_lifetime": "2.17-v.emitter_age"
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
                    "texture_height": 70,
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
