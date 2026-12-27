"""탄피 배출구 · 오른손 옆에서 새는 불꽃이 세 번 짧게 뛰고 매번 회색 연기 한 줄기가 뒤를 따릅니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.7, 'body': True, 'floor': 0, 'every': 1.52}
SECONDS = 3.04
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '6c6771', 'x': '9c99a1', 'y': 'dedad9'}
TILES = [
    (2, 3, """
.ed.
ecba
"""),
    (1, 2, """
..fe.
edecb
ccba.
"""),
    (1, 2, """
.yxx.
xggca
.gaa.
"""),
    (1, 3, """
.x..g
g...a
"""),
    (3, 3, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.38-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.1+.22*Math.floor(v.j/3)+.062*Math.mod(v.j,3));"
    "v.d=0.48;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.44+.43*v.e*v.q;"
    "v.y=1.13+.54*v.u*v.r+.12*v.s;"
    "v.z=1.06+.33*v.u;"
    "v.turn=v.sa*66*v.u;"
    "v.frame=v.u<.23?(Math.mod(v.j,3)==0?1:0):(v.u<.56?2:(v.u<.82?3:4));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.77+.26*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:recoil_spark",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/recoil_spark"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.38-v.emitter_age"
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
