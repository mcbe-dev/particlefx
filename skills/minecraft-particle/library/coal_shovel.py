"""석탄 투입 · 삽 끝에서 날아간 석탄 조각들이 화구에 떨어지는 순간 붉게 달아오르며 불티를 튀깁니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.41}
SECONDS = 2.82
COLORS = {'k': '351629', 'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2', 'g': '514e5d', 'x': '858396'}
TILES = [
    (1, 1, """
xgg
ggk
gkk
"""),
    (1, 1, """
.xg.
gkkg
.kk.
"""),
    (1, 1, """
..g.
xgkk
gcka
.ab.
"""),
    (1, 1, """
.ec.
edbb
.ba.
"""),
    (2, 1, """
e
d
c
"""),
    (2, 2, """
d
c
"""),
    (2, 2, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.12*v.q);"
    "v.d=.88+.18*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=Math.min(1,v.u/.54);"
    "v.b=Math.max(0,(v.u-.54)/.46);"
    "v.x=.49*(1-v.r)+(.12+.4*v.b)*Math.cos(v.a);"
    "v.y=.84+.35*Math.sin(180*v.r)-.32*v.r+.64*v.b;"
    "v.z=.39+.96*v.r+.16*v.b*Math.sin(v.a);"
    "v.turn=v.u<.54?450*v.r:22*Math.cos(v.a);"
    "v.frame=v.u<.23?0:v.u<.46?1:v.u<.59?2:v.u<.71?3:v.u<.82?4:v.u<.93?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:coal_shovel",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/coal_shovel"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.27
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 42,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
