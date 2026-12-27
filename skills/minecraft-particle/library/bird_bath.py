"""새의 물장구 · 작은 새 옆에서 두 날개가 번갈아 수면을 두드립니다. 얇은 물막이 양옆으로 퍼졌다가 커다란 물방울로 뭉쳐 떨어집니다."""
from pixels import sprite, strip

TAGS = ['creature', 'burst']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.493}
SECONDS = 4.986
COLORS = {'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'g': 'e7aa43', 'x': 'f4dd75', 'y': '9c5828'}
TILES = [
    (5, 5, """
ggg
xgy
gy.
"""),
    (3, 5, """
.xxggg.
gxgggyy
..gyyy.
...gy..
"""),
    (3, 4, """
x......
xxg..g.
.gggxgy
..gggyy
....yy.
"""),
    (1, 5, """
.dd........
.ddc..dc...
..dddddddc.
.....cccccc
"""),
    (2, 5, """
..de...e..
.eddc.dee.
...dc.ddc.
...dc..cc.
"""),
    (4, 5, """
..ed.
.eedc
.dddc
..cc.
"""),
    (4, 5, """
d..e..
...ddc
....c.
"""),
    (5, 6, """
...d
c...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.birth=2.353-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<2?.126+.103*v.j:.329+.211*(v.j-2));"
    "v.d=v.j<2?1.516:.744;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(v.j<2?.176+.082*v.s:.246+.481*v.e);"
    "v.y=v.j<2?.265+.137*Math.cos(1241*v.u):.126+.483*v.s;"
    "v.z=.067+.134*v.q;"
    "v.turn=v.j<2?47*v.hand*Math.cos(1241*v.u):v.hand*(47-67*v.u);"
    "v.frame=v.j<2?(v.u<.86?1+Math.mod(Math.floor(v.u*7),2):0):v.u<.206?3:v.u<.426?4:v.u<.738?5:v.u<.927?6:7;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<2?.761:.844):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bird_bath",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bird_bath"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.353-v.emitter_age"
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
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 112,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
                    ]
                }
            }
        }
    }
}
