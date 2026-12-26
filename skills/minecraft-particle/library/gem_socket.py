"""보석 홈 개방 · 장비를 든 손 위에서 바깥 껍질이 양쪽으로 갈라져 보석이 드러나고 가느다란 빛이 위로 빠져나갑니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.76}
SECONDS = 3.52
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'f': 'fff9f8', 'g': 'd48620', 'x': 'ffcf60', 'y': 'fff8af'}
TILES = [
    (2, 3, """
xgg
gga
"""),
    (2, 2, """
.xgg
ggba
gaa.
"""),
    (2, 2, """
..x
.gg
ga.
"""),
    (2, 2, """
.ed.
edcb
dcba
"""),
    (1, 1, """
.eff.
efedc
fedcb
dccba
.bba.
"""),
    (2, 1, """
.y.
.f.
efe
.e.
.d.
"""),
    (3, 3, """
d
c
"""),
    (3, 3, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.62-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j<2?.12:v.j==2?.34:.69);"
    "v.d=v.j<2?.76:v.j==2?.95:.68;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.34+(v.j<2?v.hand*(.09+.33*v.e):0);"
    "v.y=1.14+(v.j<2?.18*v.s-.23*v.u*v.u:v.j==2?.32*v.e:.28+.77*v.u);"
    "v.z=0.52;"
    "v.turn=v.j<2?88*v.hand*v.u:0;"
    "v.frame=v.j<2?(v.u<.26?0:v.u<.62?1:v.u<.84?2:7):v.j==2?(v.u<.21?3:v.u<.81?4:7):v.u<.38?5:v.u<.75?6:7;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:gem_socket",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/gem_socket"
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
                "max_lifetime": "1.62-v.emitter_age"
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
                    "texture_height": 64,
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
