"""물 밖 한기 · 찬물에 젖은 양팔을 따라 하얀 김이 아래에서 위로 돋습니다. 어깨를 지나면 등 쪽으로 흩어집니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.37}
SECONDS = 4.74
COLORS = {'k': '426b87', 'a': '6298b1', 'b': '7eb1c6', 'c': '9dced7', 'd': 'bde6e3', 'e': 'd9f6f5', 'f': 'f9fffd'}
TILES = [
    (2, 3, """
.ec.
.cb.
"""),
    (1, 2, """
.edc.
.cdce
.abba
"""),
    (1, 2, """
..ede.
cdc.d.
.bcba.
"""),
    (1, 3, """
.d..d
c..b.
"""),
    (1, 3, """
e..c.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.25-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.12+.167*v.i);"
    "v.d=.97+.12*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.418+.247*v.u+.041*Math.sin(535*v.u+v.a));"
    "v.y=.581+.142*v.i+.619*v.e;"
    "v.z=.066*Math.cos(v.a)-.42*v.u*v.u;"
    "v.turn=v.hand*(13+54*v.u);"
    "v.frame=(v.u<0.13?0:(v.u<0.35?1:(v.u<0.57?2:(v.u<0.82?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.69+.24*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:river_chill",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/river_chill"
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
                "max_lifetime": "2.25-v.emitter_age"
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
