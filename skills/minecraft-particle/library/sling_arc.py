"""투석 궤적 · 돌팔매가 손 옆을 한 바퀴 돌아 포물선을 그리고 착탄점에서 모래로 부서집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 5.8, 'height': 3.85, 'focus_z': 1.75, 'body': True, 'floor': 0, 'every': 1.84}
SECONDS = 3.68
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea'}
TILES = [
    (3, 3, """
.de.
dcba
cba.
"""),
    (2, 3, """
.eeed.
edccba
dcbcaa
.bbaa.
"""),
    (2, 3, """
.edcc.
dcbba.
.bbaa.
"""),
    (1, 3, """
..c..e.
.ba.c..
a..ab..
"""),
    (2, 4, """
.a..c.
...a..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.7-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.08+.061*v.j);"
    "v.d=1.05;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.ready=Math.max(0,1-3.125*v.u);"
    "v.wheel=Math.min(360,1125*v.u);"
    "v.shot=Math.clamp((v.u-.32)/.51,0,1);"
    "v.dust=Math.max(0,(v.u-.83)/.17);"
    "v.x=.35+.32*Math.cos(v.wheel)*v.ready+.53*v.sa*v.dust;"
    "v.y=1.09+.32*Math.sin(v.wheel)*v.ready+1.05*Math.sin(180*v.shot)-.94*v.shot+.32*v.dust;"
    "v.z=.72+2.68*v.shot+.14*v.ca*v.dust;"
    "v.turn=v.wheel+227*v.shot;"
    "v.frame=(v.u<0.24?0:(v.u<0.52?1:(v.u<0.83?2:(v.u<0.94?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1.06:.51):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sling_arc",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sling_arc"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.7-v.emitter_age"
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
            }
        }
    }
}
