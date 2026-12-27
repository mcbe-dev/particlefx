"""무대 띠폭죽 · 높은 곳에서 풀린 세 색의 긴 띠가 좌우로 크게 흔들리며 상체 양옆으로 쏟아집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.472}
SECONDS = 4.944
COLORS = {'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'g': 'ff757a', 'x': 'fdab86', 'y': '61d9d2', 'z': '277b91'}
TILES = [
    (4, 4, """
dc
bb
"""),
    (3, 3, """
.de
dc.
cb.
.bc
"""),
    (3, 1, """
.de
dc.
cc.
.bc
..b
.dc
cb.
"""),
    (3, 1, """
.gd
gx.
gg.
.xg
..g
.xg
gx.
"""),
    (3, 1, """
.yz
yy.
yz.
.zy
..y
.yy
yz.
"""),
    (2, 3, """
d...b
..c..
b...c
"""),
    (2, 3, """
g...x
..g..
x..g.
"""),
    (2, 3, """
y...z
..y..
z...y
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.332-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.12+.143*v.i);"
    "v.d=1.284;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*(.471+.611*v.q+.147*Math.sin(v.a+607*v.u));"
    "v.y=2.627-2.351*v.u;"
    "v.z=.147+.368*Math.sin(v.a);"
    "v.turn=28*Math.sin(831*v.u+v.a);"
    "v.frame=v.u<.09?0:v.u<.21?1:v.u<.73?2+Math.mod(v.i,3):5+Math.mod(v.i,3);"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.084):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ribbon_cascade",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ribbon_cascade"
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
                "max_lifetime": "2.332-v.emitter_age"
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
                    "texture_height": 80,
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
