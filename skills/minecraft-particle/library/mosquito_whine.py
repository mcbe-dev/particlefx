"""모기 쫓기 · 목덜미를 맴돌던 모기들이 뺨 옆으로 다가왔다가 한순간 사방으로 달아납니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.64}
SECONDS = 5.28
COLORS = {'k': '22222f', 'a': '3c4055', 'b': '595d75', 'c': '7c8298', 'd': 'a4acc0', 'e': 'c8d2e1', 'f': 'f3f8fe'}
TILES = [
    (2, 3, """
.dc.
.ak.
"""),
    (2, 2, """
e..e
.aa.
b.ka
"""),
    (2, 2, """
.dd.
baak
..a.
"""),
    (1, 3, """
.c..b
..a..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.52-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.13*v.j);"
    "v.d=1.65+.09*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.fly=Math.clamp((v.u-.67)*3,0,1);"
    "v.rad=.49+.96*v.fly+.17*Math.cos(880*v.u);"
    "v.x=v.rad*Math.cos(v.a+318*v.u);"
    "v.y=1.31+.22*v.r+.114*Math.sin(1340*v.u+v.a)+.38*v.fly;"
    "v.z=v.rad*Math.sin(v.a+318*v.u);"
    "v.turn=0;"
    "v.frame=v.u<.08?0:(v.u<.89?1+Math.mod(Math.floor(27*v.u),2):3);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.72):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mosquito_whine",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mosquito_whine"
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
                "max_lifetime": "2.52-v.emitter_age"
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
                    "texture_height": 32,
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
