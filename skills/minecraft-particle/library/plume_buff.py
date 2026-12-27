"""깃털 가속 · 가벼운 깃이 어깨를 스치고 발뒤꿈치로 모여 몸 뒤쪽 두 갈래 바람으로 풀립니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.87}
SECONDS = 3.74
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff', 'g': '8ed7c4', 'x': 'c9ffce'}
TILES = [
    (1, 2, """
..ee.
.edd.
cdc..
cb...
"""),
    (1, 1, """
....e
..eee
.eddc
eedc.
dc...
c....
"""),
    (1, 2, """
...x.
.xxd.
xdc..
bc...
"""),
    (1, 3, """
.gxxx.
xxgdba
"""),
    (1, 3, """
g..d.
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.73-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.13+.122*v.i);"
    "v.d=0.93;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.fly=Math.max(0,(v.u-.56)/.44);"
    "v.x=v.hand*(.54+.21*v.s-.17*v.e+.66*v.fly);"
    "v.y=1.45-.051*v.i-.97*v.e+.14*v.s;"
    "v.z=.15-.36*v.e-.89*v.fly;"
    "v.turn=v.hand*(37-86*v.u);"
    "v.frame=(v.u<0.16?0:(v.u<0.35?1:(v.u<0.54?2:(v.u<0.72?3:(v.u<0.87?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.81+.18*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:plume_buff",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/plume_buff"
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
                "max_lifetime": "1.73-v.emitter_age"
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
                    "texture_height": 48,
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
