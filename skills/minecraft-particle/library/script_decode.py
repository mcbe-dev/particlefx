"""고문서 해독 · 연구자 머리 위에 펼쳐진 고문서에 낯선 기호가 한 획씩 나타나고 푸른빛으로 해독됩니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.74}
SECONDS = 3.48
COLORS = {'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0', 'g': '3d2961', 'x': '664783', 'y': '098e98', 'z': '39d8d6'}
TILES = [
    (1, 1, """
..............
.ceeeeeeeeddb.
.deeeeedeeddb.
.deeeedededdb.
.deedeeeededb.
.deeeeedddeeb.
.eeeeeeeedddb.
.deeeeeeedeec.
.deeeeeeeeedb.
.deeeedeeeedb.
.deeeeedeeedb.
..ccbbbbcccb..
..............
..............
"""),
    (1, 1, """
..............
.ceeeeeeeeddb.
.deeeeedeeddb.
.deggedededdb.
.dgegeeeededb.
.dxeeeedddeeb.
.eeeeeeeedddb.
.deegeeeedeec.
.deexeeeeeedb.
.deegedeeeedb.
.deeeeedeeedb.
..ccbbbbcccb..
..............
..............
"""),
    (1, 1, """
..............
.ceeeeeeeeddb.
.deeeggdeeddb.
.deggxgededdb.
.dgegeeeededb.
.dxeeggdddeeb.
.eeeeeeeedddb.
.deegggeedeec.
.deexeeeeeedb.
.deegggeeeedb.
.deeeeedeeedb.
..ccbbbbcccb..
..............
..............
"""),
    (1, 1, """
..............
.ceeeeeeeeddb.
.deeeggdeeddb.
.deggxggdegdb.
.dgegeegegxdb.
.dxeeggddgeeb.
.eeeeeeeexddb.
.deeggggggeec.
.deexeeeexedb.
.deegggggxedb.
.deeeeedeeedb.
..ccbbbbcccb..
..............
..............
"""),
    (1, 1, """
..............
.ceeeeeeeeddb.
.deeeyydeeddb.
.deyyzyydeydb.
.dyeyeeyeyzdb.
.dzeeyyddyeeb.
.eeeeeeeezddb.
.deeyyyyyyeec.
.deezeeeezedb.
.deeyyyyyzedb.
.deeeeedeeedb.
..ccbbbbcccb..
..............
..............
"""),
    (1, 1, """
..............
..............
..............
..............
..............
..............
..............
.d...g...g....
....x...e...b.
...e...g...d..
..e...e...e...
.....b...c....
..............
..............
"""),
    (5, 7, """
...d.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.4;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=0;"
    "v.y=2.21+.04*v.s;"
    "v.z=0;"
    "v.turn=0;"
    "v.frame=(v.u<0.1?0:(v.u<0.21?1:(v.u<0.36?2:(v.u<0.53?3:(v.u<0.83?4:(v.u<0.92?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.9):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:script_decode",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/script_decode"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.6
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
                    "0.5*v.size",
                    "0.5*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 16,
                    "texture_height": 112,
                    "uv": [
                        "v.flip<0?16:0",
                        "16*v.frame"
                    ],
                    "uv_size": [
                        "16*v.flip",
                        16
                    ]
                }
            }
        }
    }
}
