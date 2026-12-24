"""마나 집속 · 두 갈래의 푸른 입자가 안쪽으로 흘러 작은 핵을 만듭니다."""
from pixels import sprite
from PIL import Image

TAGS = ['magic', 'orbit']
PREVIEW = {'width': 5.9, 'height': 4.45, 'focus_z': 1.764, 'body': True, 'floor': 0, 'every': 2.26}
SECONDS = 4.52
LAYERS = [
    # gem
    (22, 22, 'grow', {'b': '227ac3', 'c': '32b9ef', 'd': '78efff', 'e': 'b1ffff', 'f': 'f6ffff'}, """
..d..
.efc.
dfecb
.ecb.
..b..
"""),
    # pearl
    (19, 19, 'grow', {'a': '264570', 'b': '227ac3', 'c': '32b9ef', 'd': '78efff', 'e': 'b1ffff', 'f': 'f6ffff'}, """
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
    "v.birth=2.09-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*30-0.74));"
    "v.slot=Math.floor(v.id/1);"
    "v.role=v.slot<19?0:v.slot<20?1:1;"
    "v.j=v.slot-(v.role==0?(0):(19));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(19):(1);"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.058):(1.03))-v.j*(v.role==0?(0.058):(0));"
    "v.duration=v.role==0?(0.87):(1);"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?((1-v.u)*1.55*Math.cos(v.j*143+274*v.u)):(0);"
    "v.y=v.role==0?(1.16+(1-v.u)*1.02*Math.sin(v.j*143+274*v.u)):(1.07+0.1*Math.sin(360*v.u));"
    "v.z=v.role==0?(3.3-2.61*v.u):(1.08);"
    "v.turn=v.role==0?(0):(54);"
    "v.size=v.show*(v.role==0?(1):(0.61));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mana_charge",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mana_charge"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.6877
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 30,
                "max_particles": 20
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.09-v.emitter_age"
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
                    "texture_width": 96,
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
