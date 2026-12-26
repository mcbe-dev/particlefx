"""축하 연발 · 축하하는 자리에서 세 가닥의 불씨가 서로 다른 높이로 올라가고 끝에서 작은 금빛 별똥이 사방으로 쏟아집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.27}
SECONDS = 4.54
COLORS = {'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2', 'f': 'ffffff'}
TILES = [
    (3, 3, """
ed
cb
"""),
    (2, 2, """
fed
.c.
.a.
"""),
    (1, 1, """
..f..
.efe.
ffeff
.ede.
..d..
"""),
    (1, 1, """
..f...
e.d..e
.d.ed.
..d...
e...e.
"""),
    (2, 2, """
e..
.d.
..c
"""),
    (3, 3, """
d
c
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.13-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,17);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.08+.34*Math.floor(v.j/6)+(Math.mod(v.j,6)==0?0:.45));"
    "v.d=Math.mod(v.j,6)==0?.56:.64;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.kind=Math.mod(v.j,6);"
    "v.sideway=Math.floor(v.j/6)-1;"
    "v.height=v.sideway==0?2.14:1.49+.19*v.sideway;"
    "v.lift=v.kind==0?Math.min(1,v.u/.79):1;"
    "v.rad=v.kind==0?0:.49*v.e;"
    "v.fall=v.kind==0?0:v.u*v.u;"
    "v.x=v.sideway*.76*v.lift+v.rad*Math.cos(v.a);"
    "v.y= .16+v.height*v.lift+v.rad*Math.sin(v.a)-.68*v.fall;"
    "v.z=.34*v.sideway*v.lift+.39*v.rad*Math.sin(2*v.a);"
    "v.turn=v.kind==0?22*v.sideway:38*Math.cos(v.a);"
    "v.frame=v.kind==0?(v.u<.45?0:v.u<.76?1:v.u<.9?2:3):v.u<.41?4:v.u<.74?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sky_release",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sky_release"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.923
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 54
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.13-v.emitter_age"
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
