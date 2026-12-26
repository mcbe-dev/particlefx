"""통곡의 관통살 · 무거운 영혼 화살이 느리게 전진하며 뒤에 옅은 해골 잔상을 남깁니다."""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'drift']
PREVIEW = {'width': 8.1, 'height': 4.45, 'focus_z': 2.842, 'body': True, 'floor': 0, 'every': 2.46}
SECONDS = 4.92
LAYERS = [
    # fletch
    (11, 21, 'flash', {'a': '153946', 'b': '115a6a', 'c': '1c9199', 'd': '45dede', 'e': '92ffe4', 'f': 'eaffd5', 'w': 'ffffff'}, """
....................d....
edc.................fe...
.dec...............cffe..
..deccccccccccccccdefffe.
.efeeeeeeeeeeeeeeeefffffw
dcb.................ccb..
ba..................ab...
"""),
    # wisphead
    (19, 19, 'spark', {'a': '153946', 'b': '115a6a', 'c': '1c9199', 'd': '45dede', 'e': '92ffe4', 'f': 'eaffd5'}, """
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
    # wavelet
    (12, 21, 'pulse', {'d': '45dede', 'e': '92ffe4', 'f': 'eaffd5'}, """
ff....................ff
.ee..................ee.
..dd................dd..
...eeed..........deee...
......ddee....eedd......
..........eeee..........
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
    "v.birth=2.29-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*30-0.001));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:v.slot<8?1:v.slot<11?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(8)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(7):(3));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.12):(v.role==1?(0.36):(0.7)))-v.j*(v.role==0?(0):(v.role==1?(0.19):(0.44)));"
    "v.duration=v.role==0?(1.48):(v.role==1?(0.73):(0.53));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.role==1?(v.hand*(.11+.25*v.u)):(0));"
    "v.y=v.role==0?(1.22):(v.role==1?(1.23+.4*v.e):(1.18));"
    "v.z=v.role==0?(.84+4.0942*v.u):(v.role==1?(1.23+3.72*v.q):(2.51+v.j*1.53));"
    "v.turn=v.role==0?(0):(v.role==1?(v.hand*8):(180));"
    "v.size=v.show*(v.role==0?(1.17):(v.role==1?(0.71):(1.11)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(v.role==0?(90):(v.role==1?(0):(0)));"
    "v.pitch=v.role==0?(38):(v.role==1?(0):(-69));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wailing_flight",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wailing_flight"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.7543
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 44
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.29-v.emitter_age"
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
                "rotation": "v.turn*v.side"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "1.5*v.size",
                    "1.5*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "-v.side*Math.sin(v.axis)*Math.cos(v.pitch)",
                        "v.side*Math.sin(v.pitch)",
                        "v.side*Math.cos(v.axis)*Math.cos(v.pitch)"
                    ]
                },
                "uv": {
                    "texture_width": 144,
                    "texture_height": 288,
                    "uv": [
                        "48*v.role+(v.flip*v.side<0?48:0)",
                        "48*v.frame"
                    ],
                    "uv_size": [
                        "48*v.flip*v.side",
                        48
                    ]
                }
            }
        }
    }
}
