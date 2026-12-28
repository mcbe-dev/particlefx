"""적혈 인력 · 전방 두 지점에서 뽑은 붉은 핏줄기가 시전자 쪽으로 말려들어 양손에 흡수됩니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 5.72, 'height': 3.85, 'focus_z': 1.71, 'body': True, 'floor': 0, 'every': 1.92}
SECONDS = 3.84
COLORS = {'k': '351b36', 'a': '7c193a', 'b': 'c52a4a', 'c': 'fa4857', 'd': 'ff936c', 'e': 'ffd79b', 'f': 'fffbed'}
TILES = [
    (2, 4, """
.edc.
dcba.
"""),
    (1, 4, """
.eedcba
dccbaa.
"""),
    (2, 4, """
.dc..b
ba..a
"""),
    (3, 4, """
.cb.
ba.
"""),
    (4, 4, """
a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.78-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.14+.107*v.i);"
    "v.d=0.81;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.angle=396*v.u+23*v.i;"
    "v.x=v.hand*(.8-.46*v.e+.36*v.s*Math.cos(v.angle));"
    "v.y=1.17+.13*v.l+.43*Math.sin(v.angle)*v.s;"
    "v.z=3.42-2.28*v.u;"
    "v.turn=v.hand*(v.angle+31);"
    "v.frame=(v.u<0.13?0:(v.u<0.38?1:(v.u<0.57?2:(v.u<0.79?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
    "v.reach=(.69+.31*v.l);"
    "v.x=v.x*v.reach;"
    "v.y=1.68+(v.y-1.68)*v.reach;"
    "v.z=v.z*v.reach;"
    "v.size=v.size*v.reach;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sanguine_pull",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sanguine_pull"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.78-v.emitter_age"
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
