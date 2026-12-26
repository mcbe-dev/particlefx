"""썩은 발판 · 발밑의 삭은 나무가 결을 따라 길게 쪼개지고 두 갈래로 꺾여 나갑니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.66}
SECONDS = 3.32
COLORS = {'k': '261e26', 'a': '513327', 'b': '8a502d', 'c': 'bb7141', 'd': 'df9e5b', 'e': 'ffd595', 'f': 'fff3ce'}
TILES = [
    (1, 3, """
ccddaab
bcbbbaa
baakaaa
"""),
    (1, 3, """
ccd.aab
bcbcbaa
ba.kaaa
"""),
    (1, 3, """
ccd...b
bc..baa
a..kaaa
"""),
    (2, 4, """
.ccab
..aba
"""),
    (3, 4, """
c..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.54-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.1+.077*v.j);"
    "v.d=1.03+.1*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.split=Math.clamp((v.u-.25)/.75,0,1);"
    "v.x=v.hand*(.41+.44*v.q)*v.split;"
    "v.y=.089+.24*Math.sin(180*v.split);"
    "v.z=.159*v.j-.22;"
    "v.turn=v.hand*117*v.split;"
    "v.frame=(v.u<0.14?0:(v.u<0.26?1:(v.u<0.42?2:(v.u<0.79?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rotten_plank",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rotten_plank"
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
                "max_lifetime": "1.54-v.emitter_age"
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
