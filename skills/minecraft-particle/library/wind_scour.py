"""눈더미 깎임 · 지면을 핥는 눈바람이 쌓인 눈의 윗부분만 벗겨 줄지어 오른쪽으로 날려 보냅니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.92}
SECONDS = 5.84
COLORS = {'k': '28364c', 'a': '3e5981', 'b': '567dab', 'c': '7db6dc', 'd': 'acd0e9', 'e': 'd8f4fa', 'f': 'f9ffff'}
TILES = [
    (1, 3, """
..efeed
efeedcc
dccbbba
"""),
    (1, 4, """
efeddd.
dcbbbaa
"""),
    (1, 4, """
..fe..f
dcecd..
"""),
    (1, 4, """
.e..d..c
d...c...
"""),
    (1, 4, """
d.....b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.8-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,10);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.091*v.j);"
    "v.d=1.46+.17*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.fly=Math.clamp((v.u-.27)/.73,0,1);"
    "v.x=-1.38+.151*v.j+(1.03+.61*v.r)*v.fly;"
    "v.y=.126+(.29+.36*v.q)*Math.sin(157*v.fly);"
    "v.z=.79*Math.sin(v.a)+.21*v.fly;"
    "v.turn=v.hand*17*v.fly;"
    "v.frame=(v.u<0.17?0:(v.u<0.31?1:(v.u<0.53?2:(v.u<0.8?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.84+.29*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wind_scour",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wind_scour"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.573
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 33
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.8-v.emitter_age"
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
