"""지팡이 밑동 찍기 · 오른편 바닥의 작은 접점에서 흙먼지가 튀고 뒤이어 옅은 마력이 한 줄기 솟습니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 4.87, 'height': 3.85, 'focus_z': 1.31, 'body': True, 'floor': 0, 'every': 1.57}
SECONDS = 3.14
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea', 'g': '52b9d1', 'x': 'a2f5fd'}
TILES = [
    (2, 3, """
.dc.
dba.
"""),
    (1, 2, """
.dcc.
cbbaa
.ba..
"""),
    (1, 3, """
.c..a
b..a.
"""),
    (2, 2, """
.x.
xg.
.g.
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
    "v.birth=1.43-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.07+.056*v.j);"
    "v.d=.53+.27*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.41+v.sa*(v.j<5?.48*v.e:.09*v.s);"
    "v.y=.11+(v.j<5?.31*v.s:1.12*v.e);"
    "v.z=2.36+v.ca*(v.j<5?.34*v.e:.09*v.s);"
    "v.turn=v.j<5?v.sa*112*v.u:7*v.ca;"
    "v.frame=v.j<5?(v.u<.14?0:(v.u<.49?1:2)):(v.u<.62?3:4);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.74+.21*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:staff_butt",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/staff_butt"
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
                "max_lifetime": "1.43-v.emitter_age"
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
