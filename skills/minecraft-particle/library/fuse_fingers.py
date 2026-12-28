"""불린 심지 · 양손에서 각각 솟은 불씨가 앞쪽으로 모이며 길게 늘어났다 심지가 끊기는 순간 주황빛 불꽃으로 솟습니다."""
from pixels import sprite, strip

TAGS = ['glow', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.86, 'body': True, 'floor': 0, 'every': 1.88}
SECONDS = 3.76
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7'}
TILES = [
    (2, 3, """
.d.
dba.
"""),
    (1, 2, """
.edd.
ecbb
ba..
"""),
    (1, 2, """
.eef.
eddc
.cba
.ba.
"""),
    (1, 1, """
..ed.
.effd
ededa
.dca.
..ba.
"""),
    (1, 3, """
.e.d
d..a.
"""),
    (3, 3, """
.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.74-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.time=v.t-(.12+.115*v.i);"
    "v.d=0.84;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.bind=Math.min(1,2.8*v.u);"
    "v.flare=Math.clamp((v.t-.79)/(.16+.115*v.i),0,1);"
    "v.x=v.hand*(.47-.41*v.bind+.29*v.flare*v.q);"
    "v.y=1.13+.11*v.s+.61*v.flare*v.q;"
    "v.z=.99+.41*v.bind+.23*v.ca*v.flare;"
    "v.turn=v.hand*(41-49*v.bind+29*v.flare);"
    "v.frame=v.bind<.6?0:(v.t<.79?1:(v.flare<.17?2:(v.flare<.45?3:(v.flare<.79?4:5))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.96+.13*v.q):0;"
    "v.x=v.x*.65;"
    "v.y=1.68+(v.y-1.68)*.65;"
    "v.z=v.z*.65;"
    "v.size=v.size*.65;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:fuse_fingers",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/fuse_fingers"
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
                "max_lifetime": "1.74-v.emitter_age"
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
