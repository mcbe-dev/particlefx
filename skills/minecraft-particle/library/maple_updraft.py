"""Autumn leaves spiral into a rising wind column at a point ahead. Cast from the feet."""
from pixels import sprite, strip

TAGS = ['orbit', 'cloud', 'magic']
PREVIEW = {'width': 6.4, 'height': 5.5, 'every': 2.43, 'body': True, 'floor': 0, 'focus_z': 2.2}
SECONDS = 4.86

WIND = dict(a="773426",b="ce5227",c="ff922b",d="ffd563",w="fff6ce",
            g="597958",l="b2ce72",s="8bc4af",t="ccf7e4")


def texture():
    frames = []
    for pattern in [".c..c../.dc.cc./.dcdcc./ccddccb/.cbbcbb/..bab../..a....",
                    "...d../..dcc./.ccbb./.bba../.a....",
                    "....l/..llg/.llg./.gg..",
                    "...w.../..www../...w...", "td/dw",
                    "...ttttw/..ttt.../.ts...../s.......",
                    ".tttwtt./ss....ts/.......s"]:
        rows=pattern.split('/')
        frames.append({(x+(8-len(rows[0]))//2,y+(8-len(rows))//2):c
                       for (x,y),c in sprite(rows,WIND).items()})
    return strip(frames,8,8)


UPDATE = (
    "v.h=90+(v.yaw??0);"
    "v.t=v.particle_age;"
    "v.k=v.particle_random_4;"
    "v.wind=v.k<0.62;"
    "v.age=v.t-0.94*v.particle_random_2;"
    "v.u=Math.clamp(v.age/(1.12+0.22*v.particle_random_3),0,1);"
    "v.braid=Math.floor(3*v.particle_random_1);"
    "v.a=120*v.braid+475*v.u+v.particle_random_3*(v.wind?34:109);"
    "v.r=0.48+0.73*Math.pow(2*v.u-1,2)+v.particle_random_1*0.25;"
    "v.x=v.r*Math.cos(v.a);"
    "v.z=3.65+v.r*Math.sin(v.a);"
    "v.y=0.14+3.32*Math.pow(v.u,1.14)+0.25*v.particle_random_2;"
    "v.show=v.age>0&&v.u<1;"
    "v.tile=v.u>0.88?4:(v.wind?(v.u<0.15?6:5):(v.k<0.7?0:(v.k<0.82?1:(v.k<0.9?2:3))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:maple_updraft",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/maple_updraft"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 118
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 2.3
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
                "rotation": "v.wind?22*Math.cos(v.a):v.a*1.35"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "0.25*v.show",
                    "0.25*v.show"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 56,
                    "uv": [
                        0,
                        "8*(v.tile)"
                    ],
                    "uv_size": [
                        8,
                        8
                    ]
                }
            }
        }
    }
}
