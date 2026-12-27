"""장미가시 분열 · 명중점에서 뻗은 녹색 가시가 붉은 꽃잎을 밀어내고 끝부터 말리며 부서집니다."""
# Spawn at the exact hit point. PREVIEW.floor gives the display height only.
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.08, 'every': 1.71}
SECONDS = 3.42
COLORS = {'k': '202435', 'a': '41502b', 'b': '54873a', 'c': '8cbf40', 'd': 'dce860', 'e': 'fff1a8', 'f': 'fffff5', 'g': 'ab2351', 'x': 'ed4766', 'y': 'ffa695'}
TILES = [
    (2, 2, """
...d
..ec
.cb.
ba..
"""),
    (1, 1, """
....e
...ed
..dcb
.cbba
ba...
"""),
    (2, 2, """
.xx.
yxxg
xgg.
"""),
    (2, 3, """
.xg
g..
"""),
    (3, 3, """
a
"""),
    (3, 3, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.57-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.15+.108*v.i);"
    "v.d=0.64;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=Math.cos(v.i*60)*v.e*(v.hand>0?.46:.77);"
    "v.y=Math.sin(v.i*60)*v.e*(v.hand>0?.46:.77)-.29*v.u*v.u;"
    "v.z=.13*v.s;"
    "v.turn=v.i*60-45+(v.hand>0?0:153*v.u);"
    "v.frame=v.hand>0?(v.u<.23?0:(v.u<.63?1:4)):(v.u<.57?2:(v.u<.83?3:5));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.hand>0?1.19:.94):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:thorn_surge",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/thorn_surge"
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
                "max_lifetime": "1.57-v.emitter_age"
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
