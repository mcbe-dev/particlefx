"""갑옷 녹 번짐 · 비에 젖은 가슴판 아래쪽에 붉은 녹이 번지고 가장자리가 조각조각 일어나 떨어집니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.91}
SECONDS = 5.82
COLORS = {'k': '22222f', 'a': '3c4055', 'b': '595d75', 'c': '7c8298', 'd': 'a4acc0', 'e': 'c8d2e1', 'f': 'f3f8fe', 'g': '823d25', 'x': 'd7772a', 'y': 'e7a557'}
TILES = [
    (1, 3, """
.dca.
cbaa.
"""),
    (1, 2, """
.edcb
dcgab
acgga
"""),
    (1, 2, """
.ccxb
cgxga
ggaxa
"""),
    (1, 2, """
.gx..b
xg..a.
..ag..
"""),
    (1, 3, """
x..a.
...g.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.79-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.161*v.j);"
    "v.d=1.39+.12*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.fall=Math.clamp((v.u-.62)/.38,0,1);"
    "v.x=.175*Math.cos(v.a)+.219*v.hand*v.fall;"
    "v.y=.89+.064*v.j-.69*v.fall*v.fall;"
    "v.z=.171+.07*v.r+.219*v.fall;"
    "v.turn=v.hand*111*v.fall;"
    "v.frame=(v.u<0.17?0:(v.u<0.33?1:(v.u<0.68?2:(v.u<0.87?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.68+.12*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rust_bloom",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rust_bloom"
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
                "max_lifetime": "2.79-v.emitter_age"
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
