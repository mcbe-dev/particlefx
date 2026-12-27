"""석상의 눈이 뜨일 때 · 양쪽 돌눈이 천천히 열립니다. 가운데 붉은 눈이 뜨이자 세 눈의 빛이 아래로 가늘게 흘러내립니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.41}
SECONDS = 4.82
COLORS = {'k': '22222f', 'a': '3c4055', 'b': '595d75', 'c': '7c8298', 'd': 'a4acc0', 'e': 'c8d2e1', 'f': 'f3f8fe', 'g': 'ab1433', 'x': 'ff3434', 'y': 'ffe2ab'}
TILES = [
    (2, 5, """
cdddbbc
baaaakb
"""),
    (2, 4, """
.cccdd.
caxxxab
baaaaka
"""),
    (1, 3, """
..ccdcc..
.bagxgab.
baxxyxxab
.agxxxga.
..baaak..
"""),
    (2, 4, """
.acgxa.
..gxg..
..gx...
...g...
"""),
    (3, 5, """
g...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.29-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(v.j==2?.54:.113+.111*v.j);"
    "v.d=1.84-.127*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.drip=Math.clamp((v.u-.67)/.33,0,1);"
    "v.x=v.j<2?v.hand*.489:0;"
    "v.y=1.18+.471*v.i-.56*v.drip;"
    "v.z=-0.14;"
    "v.turn=0;"
    "v.frame=(v.u<0.18?0:(v.u<0.31?1:(v.u<0.69?2:(v.u<0.86?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.36):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:watcher_idol",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/watcher_idol"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.29-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
