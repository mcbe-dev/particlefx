"""불기둥 회오리 · 불이 바닥을 훑으며 한데 모입니다. 곧게 말려 올라간 불줄기가 서로 벌어져 연기가 됩니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.72}
SECONDS = 5.44
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb', 'g': '6b4a52', 'x': 'b4826c'}
TILES = [
    (1, 3, """
.debc.
ecbbaa
"""),
    (1, 2, """
..efed
.eedc.
dcca..
"""),
    (1, 2, """
..fe.
..edc
.dcb.
cba..
"""),
    (1, 3, """
.xg.g.
xg..ga
"""),
    (1, 3, """
g..ga
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.6-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.115+.066*v.j);"
    "v.d=1.46+.12*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.rad=.17+.92*(1-v.e)+.47*v.u*v.u;"
    "v.x=v.rad*Math.cos(v.a+518*v.u);"
    "v.y=.159+2.28*v.u;"
    "v.z=v.rad*Math.sin(v.a+518*v.u)-.51;"
    "v.turn=43-39*v.s;"
    "v.frame=(v.u<0.16?0:(v.u<0.39?1:(v.u<0.72?2:(v.u<0.91?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.3):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ember_tornado",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ember_tornado"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.6-v.emitter_age"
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
