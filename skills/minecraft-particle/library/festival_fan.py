"""오색 폭죽 부채 · 발치 양옆에서 솟은 불꽃 다섯 줄기가 부채꼴로 벌어져 끝마다 색색의 불똥을 흩뿌립니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.13}
SECONDS = 4.26
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': 'fb566a', 'x': '5be2b2', 'y': '659fea', 'z': 'de77ee'}
TILES = [
    (2, 2, """
fc
cb
"""),
    (2, 1, """
e
d
c
"""),
    (2, 1, """
d
c
b
"""),
    (1, 2, """
ggg
c.b
"""),
    (1, 2, """
g..g
.c..
"""),
    (1, 2, """
xxx
c.b
"""),
    (1, 2, """
x..x
.c..
"""),
    (1, 2, """
yyy
c.b
"""),
    (1, 2, """
y..y
.c..
"""),
    (1, 2, """
zzz
c.b
"""),
    (1, 2, """
z..z
.c..
"""),
    (1, 2, """
eee
d.b
"""),
    (1, 2, """
e..e
.d..
"""),
    (2, 2, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.99-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.126+.111*v.i);"
    "v.d=.88+.071*v.i;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.b=59-11*v.i;"
    "v.x=v.hand*(.38+1.159*v.e*Math.sin(v.b));"
    "v.y=.12+2.21*v.e*Math.cos(v.b)-.294*v.u*v.u;"
    "v.z=.01+.21*v.q;"
    "v.turn=v.hand*(v.b+24*v.u);"
    "v.frame=v.u<.09?0:v.u<.29?1:v.u<.51?2:v.u<.77?3+2*v.i:v.u<.94?4+2*v.i:13;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.94):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:festival_fan",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/festival_fan"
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
                "max_lifetime": "1.99-v.emitter_age"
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
                    "texture_height": 84,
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
