"""나무껍질 방패 · 나무껍질이 정면에서 단단히 말려 충격을 받아내고 부서진 끝이 양옆으로 벗겨집니다."""
from pixels import sprite, strip

TAGS = ['structure', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.74, 'body': True, 'floor': 0, 'every': 1.87}
SECONDS = 3.74
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea', 'g': '669335', 'x': 'a7c94d'}
TILES = [
    (3, 3, """
.dc.
cba.
bka.
"""),
    (2, 2, """
.gxe..
gdcbcb
dcacab
bbaba.
.aa...
"""),
    (1, 2, """
..gge..
.xgdcb.
ddcaba.
cba.aa.
ba..aa.
...a...
"""),
    (2, 3, """
.g.c.
dc...
a..ba
"""),
    (2, 4, """
.c..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.73-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.12+.052*v.j);"
    "v.d=0.92;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.peel=Math.max(0,2.23*v.u-1.23);"
    "v.x=(.51-.23*v.s+.46*v.peel)*v.sa;"
    "v.y=1.03+.43*v.ca-.57*v.peel*v.peel;"
    "v.z=1.21-.24*v.s+.33*v.peel*v.q;"
    "v.turn=v.a+62*v.s+79*v.peel;"
    "v.frame=(v.u<0.12?0:(v.u<0.51?1:(v.u<0.72?2:(v.u<0.89?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03+.32*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rind_guard",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rind_guard"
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
