"""반향 상쇄 · 양옆에서 휘어진 음파가 맞부딪친 지점에서 납작해지며 푸른 불꽃으로 흩어집니다."""
# Spawn at the exact hit point. PREVIEW.floor gives the display height only.
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.08, 'every': 2.13}
SECONDS = 4.26
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff', 'g': '51bce5', 'x': 'a8fcff'}
TILES = [
    (1, 2, """
...ee.
..dc..
.cb...
ba....
"""),
    (1, 1, """
.edc.
.dcb.
.dc..
.cb..
.ba..
"""),
    (1, 2, """
..gx.
.xxgg
.ggb.
"""),
    (1, 3, """
.x..g
g..b.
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
    "v.birth=1.99-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.14+.113*v.i);"
    "v.d=0.93;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.fold=Math.clamp(v.u/.41,0,1);"
    "v.split=Math.max(0,2*v.u-1);"
    "v.x=v.hand*(1.01-.93*v.fold+.29*v.sa*v.split);"
    "v.y=(.19*v.i-.47)*(.81+.41*v.s)+.47*v.ca*v.split;"
    "v.z=.17*v.ca*v.s;"
    "v.turn=v.hand*(43*v.l+97*v.split);"
    "v.frame=(v.u<0.17?0:(v.u<0.34?1:(v.u<0.57?2:(v.u<0.81?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sound_null",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sound_null"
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
                "max_lifetime": "1.99-v.emitter_age"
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
