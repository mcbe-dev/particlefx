"""젖은 장비 급속 건조 · 젖은 장비가 열기에 닿자 장화에서 어깨까지 차례로 물방울이 끓어오릅니다. 옷깃의 물기가 마지막으로 터지면 흰 김이 양옆으로 풀립니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.917}
SECONDS = 5.834
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff', 'g': 'f4964b', 'x': 'ffdb84', 'y': 'c4cad7', 'z': '969db3'}
TILES = [
    (3, 3, """
..ef..
.fedd.
.eccdb
.dcbb.
..ba..
"""),
    (3, 4, """
.de..d
.cfecc
bbbecc
.agxga
"""),
    (2, 4, """
.ee.y..
ecxfeb.
.dggccx
..azz..
"""),
    (2, 3, """
..efey.
.f..eyz
eyxeyyy
.yzz.zy
..yzz..
"""),
    (2, 4, """
.fe...ey
fyee.fee
.yzz..yy
...yyz..
"""),
    (1, 4, """
..eey..e.
.ey...yf.
y..e..zy.
...y...z.
"""),
    (2, 4, """
e...y...
..y...e.
..z...y.
"""),
    (2, 5, """
.e....y.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.797-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*10-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.228+.224*v.i);"
    "v.d=1.551-.064*v.i;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.arm=v.i>1;"
    "v.steam=Math.clamp((v.u-.281)/.679,0,1);"
    "v.x=v.hand*(.263+.183*v.arm+.152*v.steam+.424*v.steam*v.steam+.066*Math.sin(v.a+388*v.steam));"
    "v.y=.167+.223*v.i+.052*Math.sin(690*v.u)*(1-v.steam)+.269*v.steam+.527*v.steam*v.steam;"
    "v.z=.198-.316*v.steam+.087*Math.cos(v.a);"
    "v.turn=v.hand*(12*v.s-29*v.steam);"
    "v.frame=(v.u<0.182?0:(v.u<0.315?1:(v.u<0.462?2:(v.u<0.593?3:(v.u<0.744?4:(v.u<0.863?5:(v.u<0.941?6:7)))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.073+.138*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:flash_dry",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/flash_dry"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.243
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 30,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.797-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 96,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
