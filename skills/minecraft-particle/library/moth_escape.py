"""밤나방 분산 · 몸의 윤곽을 따라 나타난 밤나방이 날개를 접고 펴며 바깥으로 흩어집니다."""
from pixels import sprite
from PIL import Image

TAGS = ['creature', 'drift']
PREVIEW = {'width': 4.7, 'height': 4.45, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.05}
SECONDS = 4.1
LAYERS = [
    # moth
    (21, 21, 'pulse', {'a': '594171', 'b': '8a6ed3', 'c': 'b39cfd', 'd': 'd8caff', 'e': 'fff2a6', 'f': 'ffffff'}, """
f.....f
ed.b.de
dedbded
bcefece
.adeca.
.cb.bc.
b.....b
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
    for f in (1, 3):
        atlas.paste((0,0,0,0),(0,48*f,48,48*f+48))
        for (x,y),color in sprite(['..f.f', '..ede', '..bec', '...ec', '..bb', '..c'],LAYERS[0][3]).items():
            atlas.putpixel((20+x,48*f+21+y),color)
    return atlas


UPDATE = (
    "v.birth=1.88-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.001));"
    "v.slot=Math.floor(v.id/1);"
    "v.role=v.slot<12?0:0;"
    "v.j=v.slot-(0);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=12;"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(0.1)-v.j*(0.05);"
    "v.duration=1.17;"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=(.58+1.27*v.u)*Math.cos(137*v.j+65*v.e);"
    "v.y=.19+.27*Math.mod(v.j,4)+.91*v.e+.09*Math.sin(1120*v.u);"
    "v.z=(.58+1.27*v.u)*Math.sin(137*v.j+65*v.e);"
    "v.turn=18*Math.sin(v.a+620*v.u);"
    "v.size=v.show*(0.82);"
    "v.flip=1;"
    "v.frame=v.u<0.08?0:(v.u>.91?5:(Math.sin(1320*v.u+v.a)>0?1:2));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:moth_escape",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/moth_escape"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.621
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.88-v.emitter_age"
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
                    "texture_width": 48,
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
