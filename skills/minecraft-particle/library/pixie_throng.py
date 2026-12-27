"""꼬마 요정의 호위 · 작은 요정 세 마리가 어깨 양쪽을 오가다 주인 위에서 옅은 빛을 흘리며 사라집니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['orbit', 'creature']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.02}
SECONDS = 4.04
COLORS = {'k': '223136', 'a': '1b5959', 'b': '168e79', 'c': '31d5a2', 'd': '95fba9', 'e': 'e7ffbd', 'f': 'fffff6', 'g': 'ffe177', 'x': 'fff7c5'}
TILES = [
    (1, 2, """
x...x
xx.ex
.ged.
.cdc.
"""),
    (1, 2, """
.x.x.
.xex.
.cec.
..b..
"""),
    (1, 2, """
x...x
xg.gx
.ede.
..c..
"""),
    (1, 3, """
.e.e.
..d..
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.88-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.21);"
    "v.d=1.42;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.angle=120*v.j+269*v.u;"
    "v.rise=Math.max(0,(v.u-.47)/.53);"
    "v.x=.74*Math.cos(v.angle);"
    "v.y=1.54+.28*Math.sin(2*v.angle)+.63*v.rise;"
    "v.z=.58*Math.sin(v.angle);"
    "v.turn=16*Math.cos(v.angle);"
    "v.frame=v.u<.71?Math.mod(Math.floor(13*v.u),3):(v.u<.87?3:4);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.16):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pixie_throng",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pixie_throng"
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
                "max_lifetime": "1.88-v.emitter_age"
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
