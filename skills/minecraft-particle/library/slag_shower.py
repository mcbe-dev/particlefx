"""쇳물 비산 · 쇳물 한 방울이 튀어 오른 뒤 붉은 속살이 검은 껍질에 덮입니다. 바닥에 닿으면 껍질이 깨집니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.14}
SECONDS = 4.28
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb', 'g': '544153', 'x': '868497'}
TILES = [
    (2, 2, """
.fe.
edc.
.cb.
"""),
    (2, 2, """
.ed.
fcdb
.aa.
"""),
    (2, 2, """
.dgg
geda
.ga.
"""),
    (2, 2, """
.xg.
gkag
.ka.
"""),
    (1, 3, """
d...x
.ggga
"""),
    (2, 3, """
g..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.02-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.1+.08*v.j);"
    "v.d=.93+.07*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.flight=Math.min(1,v.u/.79);"
    "v.rad=.076+(.54+.54*v.r)*v.flight;"
    "v.x=v.rad*Math.cos(v.a);"
    "v.y=.083+(.62+.74*v.q)*4*v.flight*(1-v.flight);"
    "v.z=v.rad*Math.sin(v.a);"
    "v.turn=v.hand*119*v.flight*(v.u<.79?1:0);"
    "v.frame=(v.u<0.11?0:(v.u<0.29?1:(v.u<0.51?2:(v.u<0.79?3:(v.u<0.91?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.67+.23*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:slag_shower",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/slag_shower"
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
                "max_lifetime": "2.02-v.emitter_age"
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
