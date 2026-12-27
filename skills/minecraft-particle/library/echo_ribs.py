"""가슴 튕기기 · 가슴 중앙의 하늘색 모서리가 안으로 움츠렸다가 강박에 맞춰 세 겹으로 바깥에 퍼집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.106}
SECONDS = 4.212
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'f': 'ffffff'}
TILES = [
    (3, 3, """
.de
.c.
b..
"""),
    (3, 3, """
eed.
..dc
..cb
edb.
"""),
    (2, 1, """
fde...
...ec.
....dc
.....b
....dc
..ccb.
edb...
"""),
    (1, 2, """
e......d
..d.....
....de..
......dc
....cd..
..b.....
"""),
    (2, 4, """
c....d
..b...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.966-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.118+.129*v.i+.268*Math.floor(v.i/3));"
    "v.d=0.634;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.051+.596*v.u*v.u);"
    "v.y=1.123+.079*v.s;"
    "v.z=.214+.179*v.u;"
    "v.turn=0;"
    "v.frame=(v.u<0.14?0:(v.u<0.26?1:(v.u<0.56?2:(v.u<0.78?3:4))));"
    "v.flip=0-v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.982+.041*v.i):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:echo_ribs",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/echo_ribs"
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
                "max_lifetime": "1.966-v.emitter_age"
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
