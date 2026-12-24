"""정령 강림 · 불꽃과 얼음이 반대쪽에서 합쳐져 빛의 관을 만듭니다."""
from pixels import sprite
from PIL import Image

TAGS = ['magic', 'orbit']
PREVIEW = {'width': 4.8, 'height': 4.45, 'focus_z': 1.225, 'body': True, 'floor': 0, 'every': 2.19}
SECONDS = 4.38
LAYERS = [
    # seal
    (2, 2, 'pulse', {'b': 'd9864c', 'c': 'f6b766', 'd': 'ffe296', 'e': 'fffbd5', 'f': 'ffffff', 'B': '825138', 'W': 'ffe49a'}, """
.....................BBB.....................
.....................BWB.....................
.....................BfB.....................
................bbbbbBWBbbbbb................
..............bbebbbbBWBeeeeebb..............
.......B....bbeee....BWB....eeebb....B.......
......BBB.bbee.......BBB.......bbbb.BBB......
.....BBWBBbee..........ccccc....bbbBBWBB.....
......BBfBB.................cc....BBfBB......
.......BBWBB.cc.......e.......cc.BBWBB.......
......bbBBWBB........dfd........BBWBBbb......
......bb.BBB........dc.cd........BBB.eb......
.....bbb..B........cc.d.cc........B..eeb.....
.....bb..c..........dc.cd..........c..eb.....
....be...c...........dfd...........c...eb....
....be..c.............e................eb....
...bee..c..............................eeb...
...be..c................................bb...
...be..c................................bb...
...be..c....e.........e.........e.......bb...
...be..c...dfd.......dfd.......dfd......bb...
BBBBBBBc..dc.cd.....dc.cd.....dc.cd...BBBBBBB
BWfWWWB..cc.d.cc...cc.d.cc...cc.d.cc..BWWWfWB
BBBBBBB...dc.cd.....dc.cd.....dc.cd..cBBBBBBB
...bb......dfd.......dfd.......dfd...c..eb...
...bb.......e.........e.........e....c..eb...
...bb................................c..eb...
...bb................................c..eb...
...bee..............................c..eeb...
....be................e.............c..eb....
....be...c...........dfd...........c...eb....
.....be..c..........dc.cd..........c..bb.....
.....bee..B........cc.d.cc........B..bbb.....
......be.BBB........dc.cd........BBB.bb......
......bbBBWBB........dfd........BBWBBbb......
.......BBWBB.cc.......e.......cc.BBWBB.......
......BBfBB....cc.................BBfBB......
.....BBWBBbbb....ccccc..........eebBBWBB.....
......BBB.bbbb.......BBB.......eebb.BBB......
.......B....bbeee....BWB....eeebb....B.......
..............bbeeeeeBWBbbbbebb..............
................bbbbbBWBbbbbb................
.....................BfB.....................
.....................BWB.....................
.....................BBB.....................
"""),
    # flame
    (20, 18, 'grow', {'a': '81222a', 'b': 'c43920', 'c': 'f76823', 'd': 'ffaf32', 'e': 'ffe26a', 'f': 'fffdd5'}, """
.....d....
....dc....
....ec....
..c.deb...
..edecb...
.defedcb.d
cdeffedcdb
cdefffdedb
bcdfffedcb
.bcdeedcb.
..abccba..
...aaaa...
"""),
    # snow
    (19, 20, 'grow', {'d': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff'}, """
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
    # halo
    (9, 9, 'pulse', {'b': 'd9864c', 'c': 'f6b766', 'e': 'fffbd5', 'f': 'ffffff'}, """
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
    # gem
    (22, 22, 'spark', {'b': 'd9864c', 'c': 'f6b766', 'd': 'ffe296', 'e': 'fffbd5', 'f': 'ffffff'}, """
..d..
.efc.
dfecb
.ecb.
..b..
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
    "v.birth=2.02-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:v.slot<2?1:v.slot<3?2:v.slot<4?3:v.slot<9?4:4;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(v.role==2?(2):(v.role==3?(3):(4)))));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(1):(v.role==2?(1):(v.role==3?(1):(5))));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.125):(v.role==1?(0.26):(v.role==2?(0.325):(v.role==3?(1.07):(0.58)))))-v.j*(v.role==0?(0):(v.role==1?(0):(v.role==2?(0):(v.role==3?(0):(0.1)))));"
    "v.duration=v.role==0?(1.81):(v.role==1?(0.98):(v.role==2?(0.98):(v.role==3?(0.89):(0.92))));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.role==1?(1*(1-v.u)*1.5):(v.role==2?(-1*(1-v.u)*1.5):(v.role==3?(0):(0.91*Math.cos(v.a+380*v.u)))));"
    "v.y=v.role==0?(0.035):(v.role==1?(0.88+1.24*v.u):(v.role==2?(0.88+1.24*v.u):(v.role==3?(2.17):(0.45+1.7*v.u))));"
    "v.z=v.role==0?(0):(v.role==1?(1.73-1.65*v.u):(v.role==2?(1.73-1.65*v.u):(v.role==3?(0):(0+0.91*Math.sin(v.a+380*v.u)))));"
    "v.turn=v.role==0?(100*v.u):(v.role==1?(-18):(v.role==2?(18):(v.role==3?(190*v.u):(v.a+360*v.u))));"
    "v.size=v.show*(v.role==0?(1.12):(v.role==1?(1):(v.role==2?(1):(v.role==3?(1):(1)))));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(0);"
    "v.pitch=v.role==0?(88.9):(v.role==1?(0):(v.role==2?(0):(v.role==3?(76):(0))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:divine_possession",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/divine_possession"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.921
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 20,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.02-v.emitter_age"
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
                    "texture_width": 240,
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
