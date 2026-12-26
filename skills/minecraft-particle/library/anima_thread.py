"""영혼 도관 · 푸른 혼이 굽은 궤도로 되돌아와 손목의 회복 표식에 모입니다."""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'glow']
PREVIEW = {'width': 5.41, 'height': 4.45, 'focus_z': 1.524, 'body': True, 'floor': 0, 'every': 1.9}
SECONDS = 3.8
LAYERS = [
    # wisphead
    (19, 19, 'pulse', {'a': '153946', 'b': '115a6a', 'c': '1c9199', 'd': '45dede', 'e': '92ffe4', 'f': 'eaffd5'}, """
...dd..d.
..ed..d..
.dfeeedc.
dfedddddc
dedbbbbdc
debfbbfbc
cdddbbdcb
.cbddccb.
..cbbab..
...c..b..
"""),
    # plusmark
    (20, 20, 'pulse', {'b': '187965', 'c': '2fc890', 'd': '7df7b4', 'e': 'c4ffd2', 'f': 'f4ffdd'}, """
...ff...
...ed...
...ed...
feeddeed
edcddccb
...dc...
...db...
...cb...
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
    "v.birth=1.73-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.001));"
    "v.slot=Math.floor(v.id/1);"
    "v.role=v.slot<6?0:v.slot<7?1:1;"
    "v.j=v.slot-(v.role==0?(0):(6));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(6):(1);"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.09):(0.93))-v.j*(v.role==0?(0.068):(0));"
    "v.duration=v.role==0?(0.87):(0.74);"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(v.hand*(.22+.66*v.s)*Math.cos(v.j*72+130*v.u)):(0.41);"
    "v.y=v.role==0?(1.25+.54*v.s*Math.sin(72*v.j+140*v.u)):(1.18+.32*v.u);"
    "v.z=v.role==0?(3.1-(3.1-.41)*v.u*v.u):(0.76);"
    "v.turn=0;"
    "v.size=v.show*(v.role==0?(0.8):(0.62));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:anima_thread",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/anima_thread"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.371
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.73-v.emitter_age"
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
