"""쐐기풀 따가움 · 풀숲에 스친 다리에 붉은 반점이 돋고 가느다란 흰 가시가 밖으로 빠집니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.76}
SECONDS = 3.52
COLORS = {'k': '371d34', 'a': '662649', 'b': 'a93b59', 'c': 'd55870', 'd': 'e87f92', 'e': 'f8b5b1', 'f': 'fff8e0'}
TILES = [
    (1, 2, """
.cb.
.aa.
"""),
    (1, 1, """
.dc.
eca.
.bb.
"""),
    (1, 1, """
..f.
.fc.
.ca.
"""),
    (1, 1, """
...f
..e.
.c..
"""),
    (1, 2, """
..f.
b...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.64-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,10);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.058*v.j);"
    "v.d=.71+.21*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.pull=Math.clamp((v.u-.5)*2,0,1);"
    "v.x=v.hand*(.229+.39*v.pull);"
    "v.y=.17+.7*v.r+.1*v.s;"
    "v.z=.198*Math.cos(v.a)+.27*v.pull*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.09?0:(v.u<0.36?1:(v.u<0.61?2:(v.u<0.83?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.71):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:nettle_rash",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/nettle_rash"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.573
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 33
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.64-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 30,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
