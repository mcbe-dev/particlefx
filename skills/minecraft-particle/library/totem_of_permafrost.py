"""영구동토 토템 · 중앙 문양에서 바깥 고리까지 선이 이어지고, 토템이 완성된 뒤에도 눈꽃이 계속 퍼집니다."""
import math
from pixels import sprite
from PIL import Image

TAGS = ['structure', 'orbit']
PREVIEW = {'width': 6.04, 'height': 4.45, 'focus_z': 1.833, 'body': True, 'floor': 0, 'every': 4.46}
SECONDS = 8.92
LAYERS = [
    # seal
    (2, 2, 'pulse', {'b': '548de0', 'c': '6bc8ff', 'd': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff', 'B': '825138', 'W': 'ffe49a'}, """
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
    # iceface
    (19, 16, 'flash', {'a': '345391', 'b': '548de0', 'c': '6bc8ff', 'd': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff', 'K': '3b2934', 'B': '825138', 'G': 'cd8a39', 'W': 'ffe49a'}, """
WGWWWWWWGW
GcdeffedcG
BbcdffdccB
BbcdffdccB
GWWGGGGWWG
GKaaaabbKG
BKffbbffKB
BKddbbddKB
GKaccbbaKG
GGWGddGWGG
BcaGffGacB
BcbGddGbcB
BcbGbbGbcB
GcdeffedcG
GWWWGGWWWG
KBBBBBBBBK
"""),
    # icerib
    (19, 16, 'flash', {'a': '345391', 'b': '548de0', 'c': '6bc8ff', 'd': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff', 'K': '3b2934', 'B': '825138', 'G': 'cd8a39', 'W': 'ffe49a'}, """
GWWGGGGWWG
GcddeeddcG
BbcdeedcbB
BabcddcbaB
GGWGGGGWGG
BKcGaaGcKB
BKdcGGcdKB
BKcdffdcKB
BKbcddcbKB
GGWGccGWGG
BabGccGbaB
BbcGddGcbB
BcdGddGdcB
GcdeffedcG
GWWGGGGWWG
KBBBBBBBBK
"""),
    # iceface
    (19, 16, 'flash', {'a': '345391', 'b': '548de0', 'c': '6bc8ff', 'd': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff', 'K': '3b2934', 'B': '825138', 'G': 'cd8a39', 'W': 'ffe49a'}, """
WGWWWWWWGW
GcdeffedcG
BbcdffdccB
BbcdffdccB
GWWGGGGWWG
GKaaaabbKG
BKffbbffKB
BKddbbddKB
GKaccbbaKG
GGWGddGWGG
BcaGffGacB
BcbGddGbcB
BcbGbbGbcB
GcdeffedcG
GWWWGGWWWG
KBBBBBBBBK
"""),
    # icerib
    (19, 16, 'flash', {'a': '345391', 'b': '548de0', 'c': '6bc8ff', 'd': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff', 'K': '3b2934', 'B': '825138', 'G': 'cd8a39', 'W': 'ffe49a'}, """
GWWGGGGWWG
GcddeeddcG
BbcdeedcbB
BabcddcbaB
GGWGGGGWGG
BKcGaaGcKB
BKdcGGcdKB
BKcdffdcKB
BKbcddcbKB
GGWGccGWGG
BabGccGbaB
BbcGddGcbB
BcdGddGdcB
GcdeffedcG
GWWGGGGWWG
KBBBBBBBBK
"""),
    # icecap
    (19, 19, 'flash', {'c': '6bc8ff', 'd': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff', 'G': 'cd8a39', 'W': 'ffe49a', 'w': 'ffffff'}, """
WGWWWWWWGW
GGccccccGG
WcddeeddcW
WcdeffedcW
WcefwffecW
WceffwfecW
WcdeffedcW
WcddeeddcW
GGccccccGG
WGWWWWWWGW
"""),
    # icecap
    (19, 19, 'flash', {'c': '6bc8ff', 'd': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff', 'G': 'cd8a39', 'W': 'ffe49a', 'w': 'ffffff'}, """
WGWWWWWWGW
GGccccccGG
WcddeeddcW
WcdeffedcW
WcefwffecW
WceffwfecW
WcdeffedcW
WcddeeddcW
GGccccccGG
WGWWWWWWGW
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
]


def seal_stage(x, y):
    # Draw the five complete sigils, then trace the two rings in opposed arcs.
    x, y = x-22, y-22
    radius = math.hypot(x, y)
    if radius <= 3.5:
        return int(radius * 0.7)
    if radius < 13.5:
        return 3 + int((radius-6) / 2)
    arc = (math.atan2(x, -y) % math.pi) / math.pi
    if radius < 16:
        return 6 + int(arc * 6)
    # The brass fittings light up from their inner ends as the stroke passes.
    if min(abs(x), abs(y)) <= 1 or abs(abs(x)-abs(y)) <= 1:
        anchor = round(arc*4) % 4
        return 10 + 3*anchor + int((radius-16)/2)
    return 9 + int(arc * 12)


def texture():
    atlas = Image.new("RGBA", (48*len(LAYERS), 48*23))
    for col, (left, top, mode, colors, rows) in enumerate(LAYERS):
        art = sprite(rows.split(), colors)
        w, h = max(x for x,y in art)+1, max(y for x,y in art)+1
        for (x,y), color in art.items():
            if col == 0:
                start = seal_stage(x, y)
                for f in range(start, 23):
                    ink = (214, 251, 255, 255) if f == start and f < 22 else color
                    atlas.putpixel((left+x, 48*f+top+y), ink)
                continue
            noise = ((x*13 + y*17 + x*y*7) % 23)/23
            phase = {"grow": (h-y)/h, "sweep": x/w, "fall": y/h,
                     "spark": noise, "flash": 0,
                     "pulse": ((x/w-.5)**2+(y/h-.5)**2)**.5 * 1.45}[mode]
            if 1 <= col <= 4:
                # Build from the lowest two rows. The bright seam cools as the next tier forms.
                for f in range((h-1-y)//2, 8):
                    edge = f < 7 and y == h-2*(f+1)
                    atlas.putpixel((48*col+left+x,48*f+top+y), (186,248,255,255) if edge else color)
                continue
            for f in range(6):
                if f<2 and phase > (0.4,0.76)[f]:
                    continue
                if not (1 <= col <= 6) and f>2 and (phase if mode=="sweep" else noise) < (0.19,0.49,0.81)[f-3]:
                    continue
                atlas.putpixel((48*col+left+x,48*f+top+y),color)
    return atlas


UPDATE = (
    "v.birth=4.28-v.particle_lifetime;"
    "v.tick=Math.clamp(Math.floor(v.birth*20-0.001),0,35);v.id=v.tick<2?v.tick:(v.tick<8?2*(v.tick-1):v.tick+6);"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:v.slot<2?1:v.slot<3?2:v.slot<4?3:v.slot<5?4:v.slot<6?5:v.slot<7?6:7;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(v.role==2?(2):(v.role==3?(3):(v.role==4?(4):(v.role==5?(5):(v.role==6?(6):(7))))))));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(1):(v.role==2?(1):(v.role==3?(1):(v.role==4?(1):(v.role==5?(1):(v.role==6?(1):(14)))))));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=45*v.j;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?0.13:(v.role==7?1.43+0.11*v.j:1.13));"
    "v.duration=v.role==0?4.08:(v.role==7?1.2:2.65);"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.tier=Math.clamp(Math.floor(v.time/0.095),0,7);"
    "v.show=v.time>=0&&v.time<v.duration&&(v.role==0||v.role==7||v.side>0);"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.role==1?(.45*Math.sin(17)):(v.role==2?(.45*Math.sin(107)):(v.role==3?(.45*Math.sin(197)):(v.role==4?(.45*Math.sin(287)):(v.role==5?(0):(v.role==6?(0):((0.41+v.u)*Math.cos(v.a+110*v.u))))))));"
    "v.y=v.role==0?0.035:(v.role==7?0.43+0.71*v.s:(v.role==5?0.04+0.18*(1+v.tier):(v.role==6?0.04:0.76)));"
    "v.z=v.role==0?(3.27):(v.role==1?(3.27+.45*Math.cos(17)):(v.role==2?(3.27+.45*Math.cos(107)):(v.role==3?(3.27+.45*Math.cos(197)):(v.role==4?(3.27+.45*Math.cos(287)):(v.role==5?(3.27):(v.role==6?(3.27):(3.27+(0.41+v.u)*Math.sin(v.a+110*v.u))))))));"
    "v.turn=v.role==0?(100*v.u):(v.role==1?(0):(v.role==2?(0):(v.role==3?(0):(v.role==4?(0):(v.role==5?(-17-(v.yaw??0)):(v.role==6?(17+(v.yaw??0)):(146*v.u)))))));"
    "v.size=v.show*(v.role==0?(1.24):(v.role==1?(1.44):(v.role==2?(1.44):(v.role==3?(1.44):(v.role==4?(1.44):(v.role==5?(1.44):(v.role==6?(1.44):(1))))))));"
    "v.flip=1;"
    "v.seal=Math.clamp(Math.floor(Math.min(v.time/0.045,(v.duration-v.time)/0.021)),0,22);"
    "v.frame=v.role==0?v.seal:v.role>=1&&v.role<=4?v.tier:v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(v.role==0?(0):(v.role==1?(17):(v.role==2?(107):(v.role==3?(197):(v.role==4?(287):(v.role==5?(0):(v.role==6?(0):(0))))))));"
    "v.pitch=v.role==0?(88.9):(v.role==1?(0):(v.role==2?(0):(v.role==3?(0):(v.role==4?(0):(v.role==5?(89.95):(v.role==6?(-89.95):(0)))))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:totem_of_permafrost",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/totem_of_permafrost"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.821
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 108
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "4.28-v.emitter_age"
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
                    "texture_width": 384,
                    "texture_height": 1104,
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
