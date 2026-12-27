"""화산재 뒤집어쓰기 · 검은 재가 머리 위로 떨어지며 이마와 양 볼에 그을음이 묻습니다. 턱 아래로 흘러내린 재만 바람에 흩어집니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.62}
SECONDS = 5.24
COLORS = {'k': '17131b', 'a': '2b2731', 'b': '403846', 'c': '574d52', 'd': '79675c', 'e': '9b8a74', 'f': 'f15826'}
TILES = [
    (2, 3, """
.db.
.a.
"""),
    (1, 2, """
cdbcb.
bcaabb
.bkaa.
"""),
    (1, 2, """
.ba.b.
bacaa.
a.b..b
"""),
    (1, 3, """
.b...b
a..a..
"""),
    (2, 3, """
c..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.5-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.102*v.j);"
    "v.d=1.61+.1*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.drop=Math.min(1,v.u/.21);"
    "v.off=Math.clamp((v.u-.59)/.41,0,1);"
    "v.x=v.hand*(.247-.116*v.q+.27*v.off);"
    "v.y=1.43+.29*v.r+.73*(1-v.drop*v.drop)-.52*v.off;"
    "v.z=.187+.098*v.r+.139*v.off;"
    "v.turn=0;"
    "v.frame=(v.u<0.21?0:(v.u<0.39?1:(v.u<0.64?2:(v.u<0.84?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.53+.17*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ash_brow",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ash_brow"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.5-v.emitter_age"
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
