"""달맞이 빙궁 · 얼음 화살 세 개가 양옆으로 벌어졌다가 초승달에서 합쳐집니다."""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'magic']
PREVIEW = {'width': 8.22, 'height': 4.45, 'focus_z': 2.901, 'body': True, 'floor': 0, 'every': 2.73}
SECONDS = 5.46
LAYERS = [
    # dart
    (11, 20, 'flash', {'a': '345391', 'b': '548de0', 'c': '6bc8ff', 'd': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff', 'B': '825138', 'W': 'ffe49a', 'w': 'ffffff'}, """
.....................f....
ffec.................ef...
.eedc...............cdef..
..ddd...............cdeef.
.wffffWWWWWWWWWWWWWWfffffw
..babBBBBBBBBBBBBBBBcdeef.
.ccc................cdef..
edbc.................ef...
.....................f....
"""),
    # moon
    (11, 13, 'grow', {'a': '345391', 'b': '548de0', 'c': '6bc8ff', 'd': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff'}, """
.......f................
.....ff.................
....fff.................
...fff..................
...fff..................
..ffff..................
.fffff..................
.ffffe..................
.fffee..................
.ffeee..................
.feeee..................
feeeee..................
.eeeeee.................
.eeeeed.................
.eeeeddd................
.eeedddd................
.eedddddd...............
..ddddddcc..............
...ddddccccc............
...dddcccccccb.........a
....dcccccccbbbbbbaaaaa.
.....ccccccbbbbbbaaaaa..
.......cccbbbbbbaaaa....
........cbbbbbbaaaa.....
.............b..........
"""),
    # snow
    (19, 20, 'flash', {'d': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff'}, """
...d..d...
....dd....
.d..dd..d.
..deffed..
dddffffddd
..deffed..
.d..dd..d.
....dd....
...d..d...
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
    "v.birth=2.56-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<3?0:v.slot<4?1:v.slot<10?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(3):(4)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(3):(v.role==1?(1):(6));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.16):(v.role==1?(1.24):(1.4)))-v.j*(v.role==0?(0.14):(v.role==1?(0):(0.1)));"
    "v.duration=v.role==0?(1.17):(v.role==1?(0.74):(0.6));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?((v.j-1)*1.87*v.s):(v.role==1?(0):(1.25*v.e*Math.cos(v.a)));"
    "v.y=v.role==0?(1.26+0.81*v.s):(v.role==1?(1.33):(1.27+1.25*v.e*Math.sin(v.a)+0.45*v.s));"
    "v.z=v.role==0?(.96+4.16*v.u):(v.role==1?(5.8):(5.71-0.42*v.u));"
    "v.turn=v.role==0?(32.8*Math.cos(180*v.u)/Math.sqrt(1+1.994*(v.j-1)*(v.j-1)*Math.pow(Math.cos(180*v.u),2))):(v.role==1?(110*v.u):(v.a+180*v.u));"
    "v.size=v.show*(v.role==0?(0.91):(v.role==1?(1):(1)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(v.role==0?(90+(v.j-1)*Math.cos(180*v.u)*(77-23*Math.pow(Math.cos(180*v.u),2))):(v.role==1?(0):(0)));"
    "v.pitch=0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lunar_aim",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/lunar_aim"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.021
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 20,
                "max_particles": 20
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.56-v.emitter_age"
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
