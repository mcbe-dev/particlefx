"""혼합 시약 반응 · 착탄점에서 두 색의 방울이 교차하며 기포를 뿜습니다."""
from pixels import sprite
from PIL import Image

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 4.9, 'height': 4.45, 'focus_z': 1.274, 'body': True, 'floor': 0, 'every': 2.08}
SECONDS = 4.16
LAYERS = [
    # pearl
    (19, 19, 'flash', {'a': '395732', 'b': '528335', 'c': '8aba35', 'd': 'b1e953', 'e': 'e1ff90', 'f': 'fffff2'}, """
...c.f.....
..fefeedd..
.fdededddc.
ceefeecdcc.
.fdedddccb.
feeeddccbbb
.edcdccbbb.
.dddccbbba.
.ddccbbbaa.
..ccbbbaa..
.....b.....
"""),
    # pearl
    (19, 19, 'flash', {'a': '8c295d', 'b': 'd84779', 'c': 'f373a0', 'd': 'ffa2bb', 'e': 'ffd6bc', 'f': 'fffff3'}, """
...c.f.....
..fefeedd..
.fdededddc.
ceefeecdcc.
.fdedddccb.
feeeddccbbb
.edcdccbbb.
.dddccbbba.
.ddccbbbaa.
..ccbbbaa..
.....b.....
"""),
    # spark
    (21, 21, 'grow', {'c': '8aba35', 'd': 'b1e953', 'e': 'e1ff90', 'f': 'fffff2'}, """
...c...
...e...
..ded..
ceefeec
..ded..
...e...
...c...
"""),
]


def texture():
    atlas = Image.new("RGBA", (48*len(LAYERS), 288))
    for col, (left, top, mode, colors, rows) in enumerate(LAYERS):
        art = sprite(rows.split(), colors)
        w, h = max(x for x,y in art)+1, max(y for x,y in art)+1
        for (x,y), color in art.items():
            noise = ((x*13 + y*17 + x*y*7) % 23)/23
            phase = {"grow": (h-y)/h, "sweep": x/w, "fall": y/h,
                     "spark": noise, "flash": 0,
                     "pulse": ((x/w-.5)**2+(y/h-.5)**2)**.5 * 1.45}[mode]
            for f in range(6):
                if f<2 and phase > (0.4,0.76)[f]:
                    continue
                if f>2 and (phase if mode=="sweep" else noise) < (0.19,0.49,0.81)[f-3]:
                    continue
                atlas.putpixel((48*col+left+x,48*f+top+y),color)
    return atlas


UPDATE = (
    "v.birth=1.91-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*30-0.74));"
    "v.slot=Math.floor(v.id/1);"
    "v.role=v.slot<10?0:v.slot<20?1:v.slot<28?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(10):(20)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(10):(v.role==1?(10):(8));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.058):(v.role==1?(0.392):(0.77)))-v.j*(v.role==0?(0.04):(v.role==1?(0.04):(0.05)));"
    "v.duration=v.role==0?(0.84):(v.role==1?(0.84):(0.73));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(1.56*v.e*Math.cos(v.a+86*v.u)):(v.role==1?(1.56*v.e*Math.cos(v.a+86*v.u)):(1.22*Math.cos(v.a)));"
    "v.y=v.role==0?(0.21+(0.52+v.q)*v.s):(v.role==1?(0.21+(0.52+v.q)*v.s):(0.27+1.48*v.u));"
    "v.z=v.role==0?(1.56*v.e*Math.sin(v.a+86*v.u)):(v.role==1?(1.56*v.e*Math.sin(v.a+86*v.u)):(1.22*Math.sin(v.a)));"
    "v.turn=v.role==0?(30*v.u):(v.role==1?(30*v.u):(0));"
    "v.size=v.show*(v.role==0?(0.43):(v.role==1?(0.43):(0.68)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:compound_phial",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/compound_phial"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.9543
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 30,
                "max_particles": 28
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.91-v.emitter_age"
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
                    "1.5*v.size",
                    "1.5*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 144,
                    "texture_height": 288,
                    "uv": [
                        "48*v.role+(v.flip<0?48:0)",
                        "48*v.frame"
                    ],
                    "uv_size": [
                        "48*v.flip",
                        48
                    ]
                }
            }
        }
    }
}
