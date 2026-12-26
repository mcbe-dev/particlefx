"""파쇄 사격 · 충전된 화살이 공기 고리를 찢고 탄착점에 균열을 냅니다."""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'burst']
PREVIEW = {'width': 7.69, 'height': 4.45, 'focus_z': 2.641, 'body': True, 'floor': 0, 'every': 1.92}
SECONDS = 3.84
LAYERS = [
    # spark
    (21, 21, 'pulse', {'c': 'f76823', 'd': 'ffaf32', 'e': 'ffe26a', 'f': 'fffdd5'}, """
...c...
...e...
..ded..
ceefeec
..ded..
...e...
...c...
"""),
    # fletch
    (11, 21, 'flash', {'a': '81222a', 'b': 'c43920', 'c': 'f76823', 'd': 'ffaf32', 'e': 'ffe26a', 'f': 'fffdd5', 'w': 'ffffff'}, """
....................d....
edc.................fe...
.dec...............cffe..
..deccccccccccccccdefffe.
.efeeeeeeeeeeeeeeeefffffw
dcb.................ccb..
ba..................ab...
"""),
    # halo
    (9, 9, 'pulse', {'b': 'c43920', 'c': 'f76823', 'e': 'ffe26a', 'f': 'fffdd5'}, """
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
    # rupture
    (16, 3, 'pulse', {'b': 'c43920', 'c': 'f76823', 'e': 'ffe26a'}, """
c..beb..c.........
c...beb...c.......
.c....beb....c....
c.....beb.....c...
......beb.........
.......beb........
..........beb.....
..........beb.....
.......beb........
....beb...........
....cbebc.........
......c.beb.c.....
......c..beb..c...
....c...beb...c...
..c....beb....c...
..c.....beb.....c.
.........beb......
.......beb........
...beb............
...beb............
......beb.........
.........beb......
........cbebc.....
......c.beb.c.....
.....c..beb..c....
......c...beb...c.
....c....beb....c.
c.....beb.....c...
...beb............
.....beb..........
........beb.......
.........beb......
.......beb........
......beb.........
......cbebc.......
......c.beb.c.....
...c..beb..c......
c...beb...c.......
c....beb....c.....
...c.....beb.....c
............beb...
..........beb.....
.......beb........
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
    "v.birth=1.75-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*30-0.001));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<4?0:v.slot<5?1:v.slot<8?2:v.slot<9?3:3;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(4):(v.role==2?(5):(8))));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(4):(v.role==1?(1):(v.role==2?(3):(1)));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.292):(v.role==1?(0.58):(v.role==2?(0.68):(0.96))))-v.j*(v.role==0?(0):(v.role==1?(0):(v.role==2?(0.11):(0))));"
    "v.duration=v.role==0?(0.51):(v.role==1?(0.39):(v.role==2?(0.54):(0.73)));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0.56*(1-v.u)*Math.cos(v.a+90*v.u)):(v.role==1?(0):(v.role==2?(0):(0)));"
    "v.y=v.role==0?(1.23+0.56*(1-v.u)*Math.sin(v.a+90*v.u)):(v.role==1?(1.22):(v.role==2?(1.19):(1.11)));"
    "v.z=v.role==0?(1.12+1.7*(1-v.u)):(v.role==1?(.84+3.7164*v.u):(v.role==2?(1.81+v.j*1.44):(5.27)));"
    "v.turn=v.role==0?(v.a+200*v.u):(v.role==1?(0):(v.role==2?(0):(20)));"
    "v.size=v.show*(v.role==0?(1):(v.role==1?(1.14):(v.role==2?(0.54):(0.84))));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(v.role==0?(0):(v.role==1?(90):(v.role==2?(0):(0))));"
    "v.pitch=v.role==0?(0):(v.role==1?(38):(v.role==2?(0):(0)));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:siege_draw",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/siege_draw"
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
                "max_lifetime": "1.75-v.emitter_age"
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
