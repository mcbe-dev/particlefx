"""뇌광 탐색파 · 바닥의 탐색파에 이어 양쪽으로 번개가 떨어집니다."""
from pixels import sprite
from PIL import Image

TAGS = ['magic', 'burst']
PREVIEW = {'width': 7.2, 'height': 4.45, 'focus_z': 2.401, 'body': True, 'floor': 0, 'every': 2.23}
SECONDS = 4.46
LAYERS = [
    # radar
    (4, 4, 'pulse', {'b': '8a6ed3', 'c': 'b39cfd', 'd': 'd8caff', 'e': 'fff2a6'}, """
....................b....................
..............bbbbbbebbbbbb..............
............bbebbbbb.eeeeeebb............
..........bbece...........eeebb..........
........bbde.c......c........bbbb........
.......bbeed..c......ccccc....bbbb.......
......bbe..d..c...........cc....bbb......
.....bbe...cd.c.............cc...ebb.....
....bbb...c..d.c..............c...ebb....
....bb...c...d.c...............c...eb....
...bbb..c.....dc................c..eeb...
...bb..c......d.c................c..eb...
..be...c.......dc................c...eb..
..be..c.........c....................eb..
.bee..c.........dc...................eeb.
.be..c...........c....................bb.
.be..c............d...................bb.
.be..c............d...................bb.
.be..c.............d..................bb.
.be..c................................bb.
be..c.................ddddcccdddddddddddb
.bb..........................ccccccc..eb.
.bb................d...............ccccb.
.bb...............d................c..eb.
.bb...............d................c..eb.
.bb..............c.................c..eb.
.bee............cd................c..eeb.
..be...........cd.................c..eb..
..be...c.......cd................c...eb..
...be..c......cd.................c..bb...
...bee..c....cd.................c..bbb...
....be...c..c.d................c...bb....
....bbe...cc.d................c...bbb....
.....bbe...ccd..............cc...ebb.....
......bbb.c.dcc.................ebb......
.......bbcb.d..ccccc..........eebb.......
........bbbd........c........eebb........
..........bbeee...........eeebb..........
............bbeeeeee.bbbbbebb............
..............bbbbbbebbbbbb..............
....................b....................
"""),
    # arc
    (2, 19, 'sweep', {'c': 'b39cfd', 'd': 'd8caff', 'e': 'fff2a6', 'f': 'ffffff'}, """
...eeeee....................................
..dffffdd...................................
..deeeedd...................................
..d.....eeeee.........................eeeeee
edd.....fffffeeeee.....eeeee.....eeeedffffdf
fddcccc.eeeedffffdd...dffffdd...dfffddeeeede
eee..........eeeedd...deeeeeeeeedeeeed......
..................eeedd.....fffdd...........
..................fffdd.....eeeee.........cc
ccc...........cccceeeee..........cc.........
............................................
............................ccccc...........
..................ccc.......................
"""),
    # hit
    (13, 13, 'pulse', {'c': 'b39cfd', 'd': 'd8caff', 'e': 'fff2a6', 'f': 'ffffff'}, """
..........fe...........
..........ff...........
..........ff...........
........e.ff...........
........c.ff..e........
.....e...cff..c........
......c..cff.c.........
...ec..c.cff.c.........
.....cc.c.fcc.e...ce...
.......cccfecc.ccc.....
fffffffffcdedcc........
efffffffceefeecfffffffe
........ccdedccffffffff
......ec.ccefc.cc......
........cc.cf.c..ce....
.......c.c.ffc.c.......
......c.c..ffe..c......
.....e..e..ff....c.....
...........ff.....e....
...........ff..........
...........ff..........
...........ff..........
...........ef..........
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
    "v.birth=2.06-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:v.slot<3?1:v.slot<5?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(3)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(2):(2));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.13):(v.role==1?(0.83):(1.01)))-v.j*(v.role==0?(0):(v.role==1?(0.53):(0.53)));"
    "v.duration=v.role==0?(1.87):(v.role==1?(0.49):(0.42));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.role==1?(v.hand*1.21):(v.hand*1.21));"
    "v.y=v.role==0?(0.035):(v.role==1?(1.65):(0.43));"
    "v.z=v.role==0?(3.37):(v.role==1?(3.83):(3.83));"
    "v.turn=v.role==0?(310*v.u):(v.role==1?(-87):(40));"
    "v.size=v.show*(v.role==0?(1.18):(v.role==1?(1.29):(1)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(0);"
    "v.pitch=v.role==0?(88.9):(v.role==1?(0):(0));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:field_overseer",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/field_overseer"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.521
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 20,
                "max_particles": 10
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.06-v.emitter_age"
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
