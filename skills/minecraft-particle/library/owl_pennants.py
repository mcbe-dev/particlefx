"""올빼미의 밤눈 · 짙은 갈색 깃이 관자놀이에서 눈을 둥글게 감쌉니다. 커다란 호박색 눈이 한꺼번에 열리고 작은 부리가 그 사이로 내려옵니다."""
from pixels import sprite, strip

TAGS = ['creature']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.294}
SECONDS = 4.588
COLORS = {'k': '30202a', 'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'f': 'fffff8', 'g': 'ffe46d', 'x': 'e89724'}
TILES = [
    (3, 3, """
bba.
.cca
..aa
"""),
    (1, 3, """
bb......
.ccdcb..
.baaaab.
..bcca..
"""),
    (1, 2, """
bb......
.cddddc.
.bggxxb.
..abbab.
..ccbc..
"""),
    (1, 1, """
bb.....
.cdddc.
.bgxgxb
.ggkkgx
.gxkkxx
.cgggxb
..abba.
"""),
    (1, 1, """
bb.....
.cdddc.
.bgfgxb
.ggkkkx
.gxkkkx
.cgggxb
..abba.
"""),
    (2, 3, """
..ba.
.xxx.
.cxa.
..a..
"""),
    (1, 2, """
...ba...
.xxxxa..
.cxxca..
..cca...
...a....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.154-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j<2?.123:.679);"
    "v.d=v.j<2?1.779:1.072;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.j<2?v.hand*.145:0;"
    "v.y=v.j<2?1.647:1.533-.089*v.e;"
    "v.z=0.285;"
    "v.turn=v.j<2?v.hand*7:0;"
    "v.frame=v.j<2?(v.u<.146?0:v.u<.306?1:v.u<.46?2:v.u<.614?3:v.u<.9?4:2):v.u<.339?5:6;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<2?.727:.643):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:owl_pennants",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/owl_pennants"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.154-v.emitter_age"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 70,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            }
        }
    }
}
