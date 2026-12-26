"""민들레 숨결 · 발밑에서 흩어진 황금 꽃가루 사이로 크림색 씨앗이 바람을 탑니다."""
from pixels import sprite
from PIL import Image

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 4.7, 'height': 4.45, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.67}
SECONDS = 5.34
LAYERS = [
    # puff
    (19, 20, 'pulse', {'a': '945630', 'b': 'd9864c', 'c': 'f6b766', 'd': 'ffe296', 'e': 'fffbd5', 'f': 'ffffff'}, """
...ee....
.eedfe.ee
.ddefffed
ecfefeedc
.dceeedb.
.bcdedcb.
..bcbbc..
...bba...
"""),
    # seed
    (20, 20, 'pulse', {'a': '945630', 'b': 'd9864c', 'c': 'f6b766', 'd': 'ffe296', 'e': 'fffbd5', 'f': 'ffffff'}, """
e...f...e
.ed.f.de.
..edeed..
...bdb...
....b....
....c....
.....a...
.....b...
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
                if mode!="flash" and f>2 and (phase if mode=="sweep" else noise) < (0.19,0.49,0.81)[f-3]:
                    continue
                atlas.putpixel((48*col+left+x,48*f+top+y),color)
    return atlas


UPDATE = (
    "v.birth=2.496-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.001));"
    "v.slot=Math.floor(v.id/1);"
    "v.role=v.slot<12?0:v.slot<21?1:1;"
    "v.j=v.slot-(v.role==0?(0):(12));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(12):(9);"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.13):(0.68))-v.j*(v.role==0?(0.045):(0.052));"
    "v.duration=v.role==0?(0.87):(1.34);"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?((.44+1.07*v.e)*Math.cos(137*v.j)):((1.08+.28*Math.mod(v.j,3))*Math.cos(v.a)+.44*v.u+.15*Math.sin(360*v.u+v.a));"
    "v.y=v.role==0?(.09+.41*v.s+.17*Math.mod(v.j,3)):(.39+(.74+.32*Math.mod(v.j,3))*v.e);"
    "v.z=v.role==0?((.44+1.07*v.e)*Math.sin(137*v.j)):((1.08+.28*Math.mod(v.j,3))*Math.sin(v.a)+.24*v.u);"
    "v.turn=v.role==0?(v.hand*51*v.u):(-21+25*Math.sin(350*v.u+v.a));"
    "v.size=v.show*(v.role==0?(0.84):(0.72));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:seed_breeze",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/seed_breeze"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.071
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 63
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.496-v.emitter_age"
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
