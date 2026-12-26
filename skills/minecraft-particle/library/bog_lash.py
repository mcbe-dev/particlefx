"""늪지 끌어내리기 · 높이 튀어오른 진흙 줄기가 안으로 휘며 앞쪽 땅을 세게 내리칩니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 4.95, 'height': 3.85, 'focus_z': 1.34, 'body': True, 'floor': 0, 'every': 2.05}
SECONDS = 4.1
COLORS = {'k': '2e2233', 'a': '544033', 'b': '777139', 'c': '989344', 'd': 'c7bc6a', 'e': 'ebdc8b', 'f': 'fff9bd'}
TILES = [
    (2, 3, """
..dc.
.dcb.
cbaa
"""),
    (2, 2, """
.
..dc
..ccb
.bba.
ba...
"""),
    (2, 2, """
..edc.
.dccbb
.cbaa.
ba...
a....
"""),
    (2, 3, """
..cb.
..ba.
.ba..
ca...
"""),
    (1, 4, """
....a..
"""),
    (1, 3, """
d.cb...d
..bacbc.
.aa...a.
"""),
    (1, 4, """
b..a...a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.91-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.time=v.t-(.13+.103*v.j);"
    "v.d=1.02;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.65+.32*v.s-.48*v.u);"
    "v.y=.18+1.89*Math.sin(180*Math.min(1,v.u*1.29));"
    "v.z=2.27+.43*v.ca;"
    "v.turn=v.hand*(19-106*v.u);"
    "v.frame=(v.u<0.09?0:(v.u<0.24?1:(v.u<0.53?2:(v.u<0.73?3:(v.u<0.764?4:(v.u<0.9?5:6))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.3-.24*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bog_lash",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bog_lash"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.91-v.emitter_age"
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
