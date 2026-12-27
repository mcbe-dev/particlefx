"""어깨를 누르는 손 · 등 뒤에서 뼈마디가 하나씩 올라와 양쪽 어깨에 창백한 손이 얹힙니다. 손끝이 휘면서 양어깨를 꾹 누르고 등 뒤로 미끄러집니다."""
from pixels import sprite, strip

TAGS = ['magic']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.493}
SECONDS = 4.986
COLORS = {'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0'}
TILES = [
    (3, 5, """
d..d..
e.ce.d
"""),
    (2, 4, """
.ed.d..d
dd.ed.ee
bc.cc.bc
"""),
    (2, 3, """
.dd.d..d
.ee.de.e
.cc.dc.c
e.de.de.
ce.cc.cb
.dcddcc.
"""),
    (2, 3, """
.cddddd.
dceeeecd
dceedccd
..ebccee
c.ed.ec.
..dd.dc.
"""),
    (1, 2, """
..cbbcc..
.ccdddc..
.bcdeddd.
ccdcecedb
d.e.de.dc
e.d.ce..d
c.b..d...
"""),
    (2, 4, """
.ddc.cc.
deedcddc
b.dc.ee.
..cc.c..
"""),
    (2, 5, """
.cb...c.
..b...b.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.353-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.121+.17*v.j);"
    "v.d=1.776;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=Math.clamp(v.u*3.27,0,1)*Math.clamp((1-v.u)*4.26,0,1);"
    "v.k=Math.sin(180*Math.clamp((v.u-.328)*1.978,0,1));"
    "v.x=v.hand*(.311+.061*(1-v.k));"
    "v.y=1.117+.374*v.b-.193*v.k;"
    "v.z=-.171+.364*v.b;"
    "v.turn=v.hand*(11-18*v.k);"
    "v.frame=(v.u<0.133?0:(v.u<0.226?1:(v.u<0.367?2:(v.u<0.463?3:(v.u<0.751?4:(v.u<0.872?5:6))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.771):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:grave_shoulders",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/grave_shoulders"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 84,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
