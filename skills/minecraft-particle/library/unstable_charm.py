"""뒤집힌 호감 · 머리 위의 온전한 하트가 갑자기 뒤집혀 어두워지고 속에서 쏟아진 보랏빛 방울이 양어깨로 떨어집니다."""
from pixels import sprite, strip

TAGS = ['icon', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.08}
SECONDS = 4.16
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'f': 'fffbf4', 'g': '753694', 'x': 'b87ee8', 'y': 'dbbcff'}
TILES = [
    (2, 3, """
dc.dc
eddcb
.bbb.
..a..
"""),
    (1, 2, """
.ed..ed.
efedeedb
eddddcbb
.dccbbb.
..cbaa..
...aa...
"""),
    (1, 2, """
.dc..dc.
edcexdcb
dcxxxxcb
.bxggcb.
..ggga..
...aa...
"""),
    (1, 2, """
.xg..xg.
xgy..ygg
gg....gg
.g....g.
..g..g..
"""),
    (1, 3, """
.x...g.
....x..
..g....
"""),
    (4, 4, """
xg
ga
"""),
    (4, 4, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.94-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j==0?.088:.71+.094*v.j);"
    "v.d=v.j==0?1.23:.58;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?0:v.hand*(.131+.29*v.e);"
    "v.y=v.j==0?2.14+.094*v.s:2.14-.79*v.u*v.u;"
    "v.z=0.056;"
    "v.turn=v.j==0?180*Math.clamp((v.u-.38)*4.2,0,1):0;"
    "v.frame=v.j==0?(v.u<.14?0:v.u<.49?1:v.u<.7?2:v.u<.83?3:4):(v.u<.73?5:6);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:unstable_charm",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/unstable_charm"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.273
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.94-v.emitter_age"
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
                    "texture_height": 70,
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
