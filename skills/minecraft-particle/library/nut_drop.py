"""도토리 낙과 · 도토리가 나뭇가지에서 떨어져 비스듬히 한 번 튀고 모자와 알맹이가 갈라집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.43}
SECONDS = 4.86
COLORS = {'k': '261e26', 'a': '513327', 'b': '8a502d', 'c': 'bb7141', 'd': 'df9e5b', 'e': 'ffd595', 'f': 'fff3ce', 'g': '5da031', 'x': 'b1d443'}
TILES = [
    (2, 3, """
...gxx
..bg..
.a....
"""),
    (2, 1, """
...a..
.bbbaa
cdccab
aabbaa
.eddb.
.cdbb.
..ba..
"""),
    (2, 3, """
.ccba.
ccbaaa
.eddb.
..ba..
"""),
    (1, 2, """
.db..a..
.bba..a.
..edd...
..cbb...
...a....
"""),
    (1, 3, """
e....a
........
..c....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.31-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.08+.16*v.j);"
    "v.d=1.29+.12*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.drop=Math.min(1,v.u/.48);"
    "v.jump=Math.clamp((v.u-.48)/.34,0,1);"
    "v.x=v.hand*(.16+.21*v.i+.38*v.jump);"
    "v.y=.113+(1.62+.45*v.q)*(1-v.drop*v.drop)+.38*Math.sin(180*v.jump);"
    "v.z=.6*Math.cos(v.a);"
    "v.turn=v.hand*(20*v.drop+240*v.jump)*(v.u<.82?1:0);"
    "v.frame=(v.u<0.08?0:(v.u<0.48?1:(v.u<0.55?2:(v.u<0.82?1:(v.u<0.94?3:4)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.91):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:nut_drop",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/nut_drop"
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
                "max_lifetime": "2.31-v.emitter_age"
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
                    "texture_height": 50,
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
