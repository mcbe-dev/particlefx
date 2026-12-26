"""부식 안개 · 상처 밑에서 녹색 거품이 터져 낮은 독안개가 깔립니다."""
from pixels import sprite
from PIL import Image

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 5.2, 'height': 4.45, 'focus_z': 1.421, 'body': True, 'floor': 0, 'every': 2.27}
SECONDS = 4.54
LAYERS = [
    # puff
    (20, 21, 'spark', {'a': '395732', 'b': '528335', 'c': '8aba35', 'd': 'b1e953', 'e': 'e1ff90', 'f': 'fffff2'}, """
..deee...
.dfefedd.
deedddeeb
edddccddb
cdcbbbbcb
.bcccbba.
..bbaba..
"""),
    # hollow
    (19, 19, 'pulse', {'b': '528335', 'c': '8aba35', 'd': 'b1e953', 'e': 'e1ff90', 'f': 'fffff2'}, """
....ddd....
..deefeed..
.dfecbcefd.
.ec.....ce.
de...e...ed
de..efe..ed
de...e...ed
.ec.....ce.
.dfecbcefd.
..deefeed..
....ddd....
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
    "v.birth=2.1-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.001));"
    "v.slot=Math.floor(v.id/1);"
    "v.role=v.slot<9?0:v.slot<16?1:1;"
    "v.j=v.slot-(v.role==0?(0):(9));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(9):(7);"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.09):(0.59))-v.j*(v.role==0?(0.052):(0.09));"
    "v.duration=v.role==0?(1.24):(0.91);"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?((1.32*v.e)*Math.cos(v.a)):((0.89)*Math.cos(v.a+31*v.u));"
    "v.y=v.role==0?(.23+.47*v.s):((0.27)+(0.94)*v.e+.12*Math.sin(v.a+240*v.u));"
    "v.z=v.role==0?(2.87+1.05*v.e*Math.sin(v.a)):((2.87)+(0.89)*Math.sin(v.a+31*v.u));"
    "v.turn=v.role==0?(v.hand*25):(v.hand*27*v.s);"
    "v.size=v.show*(v.role==0?(1.22):(0.48));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bile_bank",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bile_bank"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.821
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.1-v.emitter_age"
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
