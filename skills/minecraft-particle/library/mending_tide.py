"""회복의 물결 · 금빛 잎 무늬를 두른 초록 파동 세 겹과 회복 십자가가 솟아오릅니다."""
from pixels import sprite
from PIL import Image

TAGS = ['magic', 'glow']
PREVIEW = {'width': 5.01, 'height': 4.45, 'focus_z': 1.328, 'body': True, 'floor': 0, 'every': 2.4}
SECONDS = 4.8
LAYERS = [
    # tide
    (3, 3, 'pulse', {'a': '175252', 'c': '2fc890', 'd': '7df7b4', 'e': 'c4ffd2', 'f': 'f4ffdd', 'G': 'cd8a39', 'W': 'ffe49a'}, """
.................eefWWfee.................
..............efeeccWWccfeef..............
...........feeccccaaGGaaccccefe...........
..........feccaa....GG....aaccef..........
........efccaa..............aaccef........
.......efcaa....ddd....ddd....aacee.......
......WWWa....dd....ee....dd....aWWW......
.....eWWG...dd..............dd...GWWf.....
....efWGG..d..................d..GGWee....
....fca..e......................e..acf....
...fca....e....................e....ace...
..feca..d..c..................c..d..acfe..
..eca..d....c................c....d..ace..
..eca..d..........................d..acf..
.eca..d............................d..ace.
.fca..d............................d..acf.
.ec..d..............................d..ce.
eec..d..............................d..cef
eca..d..............................d..ace
fca....................................ace
WWGG..e............................e..GGWW
WWGG..e............................e..GGWW
fca....................................ace
eca..d..............................d..acf
efc..d..............................d..cfe
.ec..d..............................d..ce.
.eca..d............................d..ace.
.fca..d............................d..acf.
..eca..d..........................d..acf..
..fca..d....c................c....d..ace..
..eeca..d..c..................c..d..acee..
...fca....e....................e....ace...
....eca..e......................e..ace....
....feWGG..d..................d..GGWef....
.....eWWG...dd..............dd...GWWf.....
......WWWa....dd....ee....dd....aWWW......
.......fecaa....ddd....ddd....aacef.......
........efccaa..............aaccef........
..........efccaa....GG....aaccee..........
...........eefccccaaGGaaccccfee...........
..............efeeccWWccfeef..............
.................feeWWefe.................
"""),
    # tide
    (3, 3, 'pulse', {'a': '175252', 'c': '2fc890', 'd': '7df7b4', 'e': 'c4ffd2', 'f': 'f4ffdd', 'G': 'cd8a39', 'W': 'ffe49a'}, """
.................eefWWfee.................
..............efeeccWWccfeef..............
...........feeccccaaGGaaccccefe...........
..........feccaa....GG....aaccef..........
........efccaa..............aaccef........
.......efcaa....ddd....ddd....aacee.......
......WWWa....dd....ee....dd....aWWW......
.....eWWG...dd..............dd...GWWf.....
....efWGG..d..................d..GGWee....
....fca..e......................e..acf....
...fca....e....................e....ace...
..feca..d..c..................c..d..acfe..
..eca..d....c................c....d..ace..
..eca..d..........................d..acf..
.eca..d............................d..ace.
.fca..d............................d..acf.
.ec..d..............................d..ce.
eec..d..............................d..cef
eca..d..............................d..ace
fca....................................ace
WWGG..e............................e..GGWW
WWGG..e............................e..GGWW
fca....................................ace
eca..d..............................d..acf
efc..d..............................d..cfe
.ec..d..............................d..ce.
.eca..d............................d..ace.
.fca..d............................d..acf.
..eca..d..........................d..acf..
..fca..d....c................c....d..ace..
..eeca..d..c..................c..d..acee..
...fca....e....................e....ace...
....eca..e......................e..ace....
....feWGG..d..................d..GGWef....
.....eWWG...dd..............dd...GWWf.....
......WWWa....dd....ee....dd....aWWW......
.......fecaa....ddd....ddd....aacef.......
........efccaa..............aaccef........
..........efccaa....GG....aaccee..........
...........eefccccaaGGaaccccfee...........
..............efeeccWWccfeef..............
.................feeWWefe.................
"""),
    # tide
    (3, 3, 'pulse', {'a': '175252', 'c': '2fc890', 'd': '7df7b4', 'e': 'c4ffd2', 'f': 'f4ffdd', 'G': 'cd8a39', 'W': 'ffe49a'}, """
.................eefWWfee.................
..............efeeccWWccfeef..............
...........feeccccaaGGaaccccefe...........
..........feccaa....GG....aaccef..........
........efccaa..............aaccef........
.......efcaa....ddd....ddd....aacee.......
......WWWa....dd....ee....dd....aWWW......
.....eWWG...dd..............dd...GWWf.....
....efWGG..d..................d..GGWee....
....fca..e......................e..acf....
...fca....e....................e....ace...
..feca..d..c..................c..d..acfe..
..eca..d....c................c....d..ace..
..eca..d..........................d..acf..
.eca..d............................d..ace.
.fca..d............................d..acf.
.ec..d..............................d..ce.
eec..d..............................d..cef
eca..d..............................d..ace
fca....................................ace
WWGG..e............................e..GGWW
WWGG..e............................e..GGWW
fca....................................ace
eca..d..............................d..acf
efc..d..............................d..cfe
.ec..d..............................d..ce.
.eca..d............................d..ace.
.fca..d............................d..acf.
..eca..d..........................d..acf..
..fca..d....c................c....d..ace..
..eeca..d..c..................c..d..acee..
...fca....e....................e....ace...
....eca..e......................e..ace....
....feWGG..d..................d..GGWef....
.....eWWG...dd..............dd...GWWf.....
......WWWa....dd....ee....dd....aWWW......
.......fecaa....ddd....ddd....aacef.......
........efccaa..............aaccef........
..........efccaa....GG....aaccee..........
...........eefccccaaGGaaccccfee...........
..............efeeccWWccfeef..............
.................feeWWefe.................
"""),
    # bloom
    (16, 16, 'grow', {'a': '175252', 'b': '187965', 'c': '2fc890', 'd': '7df7b4', 'e': 'c4ffd2', 'f': 'f4ffdd', 'K': '3b2934', 'B': '825138', 'G': 'cd8a39', 'W': 'ffe49a'}, """
......WWWW......
.....GfeeeG.....
.....GeddcB.....
.....GedccB.....
.....GddbcB.....
.GGGGGecccGGGGG.
WfeeddeeeedddecW
WeeddeeefeeddccG
WddcceeffeddcbbG
GcccbbddedbbbbaB
.BBBBGcdcbBBBBB.
.....GcdcbB.....
.....GbccbB.....
.....GbbbaB.....
.....BGBBGB.....
......KKKK......
"""),
    # spark
    (21, 21, 'pulse', {'c': '2fc890', 'd': '7df7b4', 'e': 'c4ffd2', 'f': 'f4ffdd'}, """
...c...
...e...
..ded..
ceefeec
..ded..
...e...
...c...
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
    "v.birth=2.23-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:v.slot<2?1:v.slot<3?2:v.slot<6?3:v.slot<11?4:4;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(v.role==2?(2):(v.role==3?(3):(6)))));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(1):(v.role==2?(1):(v.role==3?(3):(5))));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.13):(v.role==1?(0.37):(v.role==2?(0.61):(v.role==3?(0.61):(0.77)))))-v.j*(v.role==0?(0):(v.role==1?(0):(v.role==2?(0):(v.role==3?(0.17):(0.1)))));"
    "v.duration=v.role==0?(0.87):(v.role==1?(0.87):(v.role==2?(0.87):(v.role==3?(1.04):(1))));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.role==1?(0):(v.role==2?(0):(v.role==3?(1.45*Math.cos(v.a)):(1.83*Math.cos(v.a+82*v.u)))));"
    "v.y=v.role==0?(0.035):(v.role==1?(0.035):(v.role==2?(0.035):(v.role==3?(0.36+v.u):(0.36+0.71*v.u+0.18*Math.sin(v.a+360*v.u)))));"
    "v.z=v.role==0?(0):(v.role==1?(0):(v.role==2?(0):(v.role==3?(0.74+1.46*Math.sin(v.a)):(0+1.83*Math.sin(v.a+82*v.u)))));"
    "v.turn=v.role==0?(34*v.u):(v.role==1?(34*v.u):(v.role==2?(34*v.u):(v.role==3?(0):(v.hand*60*v.u))));"
    "v.size=v.show*(v.role==0?(0.5):(v.role==1?(0.98):(v.role==2?(1.46):(v.role==3?(0.78):(0.71)))));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(0);"
    "v.pitch=v.role==0?(88.9):(v.role==1?(88.9):(v.role==2?(88.9):(v.role==3?(0):(0))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mending_tide",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mending_tide"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.121
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 20,
                "max_particles": 22
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.23-v.emitter_age"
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
