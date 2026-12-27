"""선회 타격 · 빗겨 맞은 지점에서 바람이 반원을 그리고 위로 튀며 타격의 방향이 꺾입니다."""
# Spawn at the exact hit point. PREVIEW.floor gives the display height only.
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.08, 'every': 1.78}
SECONDS = 3.56
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff'}
TILES = [
    (2, 4, """
.eedca
"""),
    (1, 4, """
.feeddc
edcbaa.
"""),
    (2, 4, """
.ed..c
d..a.
"""),
    (3, 4, """
c..b
"""),
    (4, 4, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.64-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.14+.067*v.j);"
    "v.d=0.76;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.63*Math.sin(241*v.u);"
    "v.y= .53*Math.cos(241*v.u)+.91*v.u*v.u;"
    "v.z=.29*v.sa*v.s;"
    "v.turn=-241*v.u;"
    "v.frame=(v.u<0.17?0:(v.u<0.38?1:(v.u<0.59?2:(v.u<0.79?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.16-.17*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:vortex_twist",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/vortex_twist"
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
                "max_lifetime": "1.64-v.emitter_age"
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
