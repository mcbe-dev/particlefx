"""눈물 훔치기 · 두 볼 위로 흐르던 눈물이 손으로 닦는 순간 한쪽으로 밀리고 작은 물방울 몇 개만 바깥으로 날아갑니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.82}
SECONDS = 3.64
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8'}
TILES = [
    (3, 3, """
ed
cb
"""),
    (3, 2, """
e
d
c
b
"""),
    (2, 1, """
.e.
.d.
.c.
dc.
bb.
"""),
    (3, 3, """
dc
b.
"""),
    (3, 3, """
e
d
"""),
    (3, 3, """
c
"""),
    (2, 3, """
d..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.68-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<2?.12:.74+.05*v.i);"
    "v.d=v.j<2?.9:.55;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.b=Math.max(0,(v.u-.73)/.27);"
    "v.x=v.j<2?v.hand*.129-.112*v.b:-.31-.47*v.e;"
    "v.y=v.j<2?1.638-.19*v.e:1.49+.17*v.s*v.q-.38*v.u*v.u;"
    "v.z=.244+.081*v.q;"
    "v.turn=v.j<2?0:70*v.u;"
    "v.frame=v.j<2?(v.u<.23?0:v.u<.45?1:v.u<.77?2:v.u<.92?3:5):v.u<.44?4:v.u<.82?6:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.61):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:tear_wipe",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/tear_wipe"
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
                "max_lifetime": "1.68-v.emitter_age"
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
                    "texture_height": 56,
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
