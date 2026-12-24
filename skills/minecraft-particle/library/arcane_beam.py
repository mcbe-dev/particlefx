"""파란 맥동포 · 고정된 금속 발사구에서 푸른 광선이 이어지고, 발사구부터 꺼집니다."""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'glow']
PREVIEW = {'width': 9.0, 'height': 4.45, 'focus_z': 3.283, 'body': True, 'floor': 0, 'every': 2.23}
SECONDS = 4.46
LAYERS = [
    # muzzle
    (17, 17, 'pulse', {'a': '264570', 'b': '227ac3', 'c': '32b9ef', 'd': '78efff', 'e': 'b1ffff', 'f': 'f6ffff', 'K': '3b2934', 'B': '825138', 'G': 'cd8a39', 'W': 'ffe49a', 'q': '1d2036', 'r': '434763', 's': '82869e', 't': 'daddec', 'w': 'ffffff'}, """
.....ttsss.....
...ttssrrrss...
..tsrGGWWWGqs..
.tsGWBBKBBBGqs.
.srGBbcccabBGr.
tsGBbdeeedabBGr
trGBcefffeabBGr
srWKcefwfeacKGr
srGBcefffeabBGr
sqGBbdeeedabBGr
.rqGBbcccabBGr.
.qrGBBBKBBBGqr.
..qrqGGGGGGrq..
...qqrrrrrqq...
.....qqqqq.....
"""),
    # ray
    (2, 20, 'sweep', {'b': '227ac3', 'c': '32b9ef', 'd': '78efff', 'e': 'b1ffff', 'f': 'f6ffff'}, """
dddddddd.......dddddddddd.......dddddddddd..
............................................
bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb
eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee
ffffffffffffffffffffffffffffffffffffffffffff
eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee
bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb
............................................
.ccccccc.......ccccccc.......ccccccc.......c
"""),
    # halo
    (9, 9, 'pulse', {'b': '227ac3', 'c': '32b9ef', 'e': 'b1ffff', 'f': 'f6ffff'}, """
..............ff...............
..............ff...............
..........bbbbffbbbbb..........
....f...bbeebbffeeeeebb........
...fff.bbee.........eebb.f.....
....fffee......c......bbfff....
.....fff........cccc...fff.....
....bbf..cc.........ccfffeb....
...bbb..cc...........ccf.ebb...
...be..cc.............cc..eb...
..bee..c...............c..eeb..
..be..c....................eb..
..be..c....................bb..
..be..c....................bb..
ffff..c....................bb..
ffff.c...................c.ffff
..bb....................c..ffff
..bb....................c..eb..
..bb....................c..eb..
..be....................c..eb..
..bee..c...............c..eeb..
...be..cc.............cc..eb...
...bbe.fcc...........cc..bbb...
....befffcc.........cc..fbb....
.....fff...cccc........fff.....
....fffbb......c......eefff....
.....f.bbee.........eebb.fff...
........bbeeeeeffbbeebb...f....
..........bbbbbffbbbb..........
...............ff..............
...............ff..............
"""),
    # burst
    (10, 10, 'pulse', {'c': '32b9ef', 'd': '78efff', 'e': 'b1ffff', 'f': 'f6ffff'}, """
.............fe..............
.............ff..............
.............ff..............
.............ff...e..........
.............ff...c..........
.............ff..c...........
......e....e.ff..c...........
.......c...c.ff..c...e.......
........c...cff.c...c........
.........c..cff.c..c.........
....ec....c.cffc..c.....ce...
......cc...c.fcc.c...ccc.....
........ccc.cfecc..cc........
fffffffffffccdedccc..........
effffffffffceefeecffffffffffe
...........ccdedccfffffffffff
.........cc.ccefc.ccc........
.......cc..c.ccfcc...cc......
.....cc...c.c.ffc.e....ce....
...ec....c..c.ff.c...........
........e..c..ff.e...........
...........c..ff.............
..........c...ff.............
..........e...ff.............
..............ff.............
..............ff.............
..............ff.............
..............ff.............
..............ef.............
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
    "v.birth=2.065-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:v.slot<4?1:v.slot<7?2:v.slot<8?3:3;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(v.role==2?(4):(7))));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(3):(v.role==2?(3):(1)));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.125):(v.role==1?(0.33):(v.role==2?(0.55):(0.86))))-v.j*(v.role==0?(0):(v.role==1?(0.1):(v.role==2?(0.1):(0))));"
    "v.duration=v.role==0?(1.88):(v.role==1?(1.22):(v.role==2?(1.12):(0.45)));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=0;"
    "v.y=1.22;"
    "v.z=v.role==0?(0.76):(v.role==1?(1.71+v.j*1.89):(v.role==2?(2.5+v.j*1.87):(6.44)));"
    "v.turn=v.role==0?(0):(v.role==1?(0):(v.role==2?(v.j*38+150*v.u):(v.u*47)));"
    "v.size=v.show*(v.role==0?(0.48):(v.role==1?(0.7):(v.role==2?(0.53):(1))));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(v.role==0?(0):(v.role==1?(90):(v.role==2?(0):(0))));"
    "v.pitch=0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:arcane_beam",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/arcane_beam"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.821
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 20,
                "max_particles": 16
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.065-v.emitter_age"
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
                    "texture_width": 192,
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
