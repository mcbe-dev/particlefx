"""발뒤축 점화 · 앞쪽 바닥을 짧게 긁는 불길이 멈추면서 탄 흙이 시전자 양옆으로 튑니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 5.06, 'height': 3.85, 'focus_z': 1.4, 'body': True, 'floor': 0, 'every': 1.71}
SECONDS = 3.42
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '452d37', 'x': '956041'}
TILES = [
    (2, 2, """
.d.
ecb
ba.
"""),
    (1, 2, """
.deee.
edcbbb
cbbaxx
"""),
    (1, 2, """
.ddb.
dcxxg
agbga
"""),
    (1, 3, """
.xgg.
ag..g
"""),
    (1, 3, """
g..a.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.57-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.1+.063*v.j);"
    "v.d=0.67;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.scrape=Math.min(1,2.5*v.u);"
    "v.spray=Math.max(0,(v.u-.39)/.61);"
    "v.x=v.hand*(.17+.63*v.spray)+.13*v.sa;"
    "v.y=.13+(.31+.33*v.q)*Math.sin(180*v.spray);"
    "v.z=2.23+.64*v.scrape-.75*v.spray;"
    "v.turn=v.hand*(16+153*v.spray);"
    "v.frame=(v.u<0.15?0:(v.u<0.4?1:(v.u<0.57?2:(v.u<0.84?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.89+.23*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:charred_heel",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/charred_heel"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.57-v.emitter_age"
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
            }
        }
    }
}
