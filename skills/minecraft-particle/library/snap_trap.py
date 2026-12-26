"""파리지옥 · 벌어진 두 잎이 지나가는 발목을 향해 한 번 맞물렸다가 다시 열립니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.25}
SECONDS = 4.5
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6', 'g': 'b8363f', 'x': 'fb9878'}
TILES = [
    (3, 9, """
.ccaa.
..ab..
"""),
    (2, 6, """
..e..e..
.dxg.gxd
.cdgggdc
..bcccab
...ab...
"""),
    (1, 5, """
d.f...f.d
dggf.fggd
.cxg.gxc.
.bcgggcb.
..bcccab.
....ab...
"""),
    (1, 6, """
.d.f.f.d.
.cdgfggb.
..cgggb..
..bcacb..
....ab...
"""),
    (1, 6, """
..ddddd..
.cceeedb.
.acgggca.
..baaab..
....ab...
"""),
    (1, 8, """
.c..e..b.
.ab...c..
....a....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.13-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.1+.127*v.j);"
    "v.d=1.45+.08*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.375*v.hand;"
    "v.y=.014+0.3125*(1.22);"
    "v.z=.29-.58*v.i;"
    "v.turn=0;"
    "v.frame=(v.u<0.1?0:(v.u<0.2?1:(v.u<0.45?2:(v.u<0.5?3:(v.u<0.69?4:(v.u<0.81?3:(v.u<0.91?1:5)))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.22):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:snap_trap",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/snap_trap"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.13-v.emitter_age"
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
                    "texture_height": 72,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
