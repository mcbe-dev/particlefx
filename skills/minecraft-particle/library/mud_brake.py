"""진창 급제동 · 발끝에서 밀린 진흙이 전방에 턱을 이루고 양끝부터 다시 낮게 주저앉습니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 4.02, 'height': 3.85, 'focus_z': 0.9, 'body': True, 'floor': 0, 'every': 1.81}
SECONDS = 3.62
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea'}
TILES = [
    (2, 3, """
..ec.
.dcb.
caab
"""),
    (1, 3, """
..ded..
.ecbbc.
ddcbaa.
bbbbaaa
"""),
    (2, 3, """
..dc..
.ccbaa
bcbaba
aaaaaa
"""),
    (2, 4, """
.c..a.
bba..a
"""),
    (2, 4, """
.a..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.67-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.time=v.t-(.11+.052*v.j);"
    "v.d=0.92;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(v.j-4)*.209*v.e;"
    "v.y=.124+.19*v.s*v.q;"
    "v.z=.64+1.13*v.e-.079*Math.abs(v.j-4);"
    "v.turn=v.ca*14*v.s;"
    "v.frame=v.u<.15?0:(v.u<.41?1:(v.u<.78-.047*Math.abs(v.j-4)?2:(v.u<.87?3:4)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.12-.24*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mud_brake",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mud_brake"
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
                "max_lifetime": "1.67-v.emitter_age"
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
