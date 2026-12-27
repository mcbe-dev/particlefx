"""거꾸로 내리는 비 · 바닥의 검은 웅덩이에서 빗방울이 솟아오릅니다. 위쪽에서 보랏빛 꼬리가 빠르게 길어집니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.71}
SECONDS = 5.42
COLORS = {'k': '18122c', 'a': '391b67', 'b': '632f9e', 'c': '8144c2', 'd': 'cb63e6', 'e': 'fc9df0', 'f': 'ffdfff'}
TILES = [
    (1, 3, """
.cbcb.
baakaa
"""),
    (1, 3, """
.eec.
cba.
"""),
    (2, 2, """
.fd.
.dc.
.b.
.a.
"""),
    (2, 1, """
.f.
.e.
.d.
.c.
.b.
.a.
"""),
    (2, 3, """
d..b
c...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.59-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.121+.077*v.j);"
    "v.d=1.24+.123*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=Math.cos(v.a)*(1.25+.26*v.r);"
    "v.y=.123+2.72*v.u*v.u;"
    "v.z=-.72+.68*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.21?0:(v.u<0.37?1:(v.u<0.55?2:(v.u<0.91?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.21):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:void_rain",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/void_rain"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 45
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.59-v.emitter_age"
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
