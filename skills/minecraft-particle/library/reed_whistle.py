"""협곡 바람길 · 바위틈에 갇힌 먼지가 가느다랗게 밀려 나옵니다. 틈 끝에서 흩어지며 어느 쪽으로 바람이 부는지 보여 줍니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.58}
SECONDS = 5.16
COLORS = {'k': '261e26', 'a': '513327', 'b': '8a502d', 'c': 'bb7141', 'd': 'df9e5b', 'e': 'ffd595', 'f': 'fff3ce'}
TILES = [
    (3, 4, """
.db.
.ba.
"""),
    (2, 4, """
eddcb.
..baa.
"""),
    (1, 4, """
.c..d.b
..a...a
"""),
    (2, 4, """
b....a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.46-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,12);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.114+.083*v.j);"
    "v.d=1.11+.11*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.tail=Math.clamp((v.u-.38)/.62,0,1);"
    "v.x=-1.39+2.71*v.u;"
    "v.y=.73+.071*Math.sin(v.a)+(.13+.51*v.q)*v.tail*v.hand;"
    "v.z=.48+.117*Math.cos(v.a)+.38*v.tail*Math.sin(v.a);"
    "v.turn=v.hand*23*v.tail;"
    "v.frame=(v.u<0.11?0:(v.u<0.43?1:(v.u<0.72?2:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.69+.13*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:reed_whistle",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/reed_whistle"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.673
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 39
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.46-v.emitter_age"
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
