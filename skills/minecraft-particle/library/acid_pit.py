"""금속 부식 자국 · 녹색 산방울이 닿은 곳이 누렇게 변하면서 금속 표면에 작은 구멍이 뚫리고 가장자리가 검게 남습니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.31}
SECONDS = 4.62
COLORS = {'k': '22222f', 'a': '3c4055', 'b': '595d75', 'c': '7c8298', 'd': 'a4acc0', 'e': 'c8d2e1', 'f': 'f3f8fe', 'g': '69b134', 'x': 'b3dc38', 'y': 'b68332'}
TILES = [
    (2, 3, """
.xg.
gag.
"""),
    (1, 2, """
.ddcd.
cggxbc
aggbaa
"""),
    (1, 2, """
.ddybd
byxxgb
bgbbga
"""),
    (1, 2, """
.dyab.
by..gb
abbbaa
"""),
    (1, 3, """
.y.ab.
.a..b.
"""),
    (1, 3, """
b...a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.19-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.08+.081*v.j);"
    "v.d=1.18+.19*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=(.19+.47*v.r)*Math.cos(v.a);"
    "v.y=.019+.001*v.j;"
    "v.z=(.19+.47*v.r)*Math.sin(v.a);"
    "v.turn=90-v.h+v.a;"
    "v.frame=(v.u<0.09?0:(v.u<0.24?1:(v.u<0.39?2:(v.u<0.64?3:(v.u<0.86?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.09+.19*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:acid_pit",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/acid_pit"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.19-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 48,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
