"""밀랍 굳히기 · 양손에서 꿀빛 밀랍이 뭉쳐 밝게 굳고 한 차례 충격을 받은 곳부터 얇은 조각이 흘러내립니다."""
from pixels import sprite, strip

TAGS = ['burst', 'magic']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.73, 'body': True, 'floor': 0, 'every': 1.98}
SECONDS = 3.96
COLORS = {'k': '3e2427', 'a': '754132', 'b': 'ae6231', 'c': 'de933c', 'd': 'fac855', 'e': 'fff3a0', 'f': 'ffffff', 'g': 'fff7d4'}
TILES = [
    (2, 2, """
.ed.
dcb
.b.
"""),
    (1, 2, """
.ddde.
edccdb
ccbbba
.bbaa.
"""),
    (1, 2, """
.fgee.
geeedd
eddddc
.dccc.
"""),
    (1, 2, """
..ge..
ed..dc
b...cb
"""),
    (2, 2, """
.e.
dcb
.a.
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
    "v.birth=1.84-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.112*v.i);"
    "v.d=1.21-.06*v.i;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.l=1-v.u;"
    "v.bind=Math.min(1,v.u*3.21);"
    "v.bump=Math.sin(180*Math.clamp((v.t-.77)*2.8,0,1));"
    "v.sag=Math.max(0,2.44*v.u-1.44);"
    "v.x=v.hand*(.34+.081*v.i-.22*v.bind+.13*v.sa*v.sag);"
    "v.y=1.16+.16*v.ca*v.bind-.49*v.sag*v.sag;"
    "v.z=1.01+.47*v.bind-.18*v.bump;"
    "v.turn=v.ca*22*v.l+88*v.sa*v.sag;"
    "v.frame=(v.u<0.16?0:(v.u<0.34?1:(v.u<0.62?2:(v.u<0.76?3:(v.u<0.91?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.19-.17*v.q):0;"
    "v.x=v.x*.71;"
    "v.y=1.68+(v.y-1.68)*.71;"
    "v.z=v.z*.71;"
    "v.size=v.size*.71;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wax_barricade",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wax_barricade"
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
                "max_lifetime": "1.84-v.emitter_age"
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
