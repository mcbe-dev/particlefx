"""증기 손날 · 두 손 사이에서 잔물방울이 한동안 떨리다가 손을 펼치는 순간 뜨거운 증기 두 줄로 밀려나갑니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'trail']
PREVIEW = {'width': 4.55, 'height': 3.85, 'focus_z': 1.15, 'body': True, 'floor': 0, 'every': 1.94}
SECONDS = 3.88
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff', 'g': 'c5cacf', 'x': 'edefef'}
TILES = [
    (2, 2, """
.ec.
dca
.b.
"""),
    (1, 2, """
..fe.
.edcb
dcba.
"""),
    (1, 2, """
..xxd.
xggedc
gdgcca
"""),
    (1, 2, """
.xxg..
xg..gg
g...gd
.g.dd.
"""),
    (1, 3, """
.g..x.
...g.
"""),
    (3, 3, """
.g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.8-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.12+.109*v.i);"
    "v.d=0.87;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.open=Math.max(0,1.64*v.u-.64);"
    "v.x=v.hand*(.19+.04*Math.sin(866*v.u)+.76*v.open);"
    "v.y=1.11+.16*v.ca+.23*v.open;"
    "v.z=.98+.11*v.sa+1.27*v.open;"
    "v.turn=v.hand*51*v.open;"
    "v.frame=(v.u<0.17?0:(v.u<0.39?1:(v.u<0.56?2:(v.u<0.73?3:(v.u<0.9?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.82+.39*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:steam_press",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/steam_press"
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
                "max_lifetime": "1.8-v.emitter_age"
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
                    "texture_height": 48,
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
