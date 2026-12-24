"""귀환 표식 · 바닥의 귀환 표식에 보랏빛 점멸 흔적이 모입니다."""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'glow']
PREVIEW = {'width': 7.3, 'height': 4.45, 'focus_z': 2.45, 'body': True, 'floor': 0, 'every': 1.37}
SECONDS = 2.74
LAYERS = [
    # trap
    (4, 4, 'pulse', {'b': '694097', 'c': 'a660ed', 'd': 'd19bff', 'e': 'ffc8ff', 'f': 'fff5ff'}, """
....................b....................
..............bbbbbbebbbbbb..............
..........f.bbebbbbb.eeeeeebb............
.........fffeee...........eeefb..........
........bbfe........c.......fffbb........
.......bbee..........ccccc...fbbbb.......
......bbe.................cc....bbb......
.....bbe...cc...............cc...ebb.....
....bbb...c..d.............d..c...ebb....
....bb...c...ddd.........ddd...c...eb....
...bbb..c....d..dd.....dd..d....c..eeb...
...bb..c.....d....dd.dd....d.....c..eb...
..be...c.....d......d......d.....c...eb..
..be..c......d....dd.dd....d.........eb..
.bee..c......d..dd.....dd..d.........eeb.
.be..c.......ddd.........ddd..........bb.
.be..c.......d.............d..........bb.
.be..c.....ddd......e......ddd........bb.
.be..c...dd..d.....dfd.....d..dd......bb.
fff..c.dd....d....dc.cd....d....dd....bb.
fff.c.d......d...cc.d.cc...d......d.c.fff
.bb....dd....d....dc.cd....d....dd.c..fff
.bb......dd..d.....dfd.....d..dd...c..eb.
.bb........ddd......e......ddd.....c..eb.
.bb..........d.............d.......c..eb.
.bb..........ddd.........ddd.......c..eb.
.bee.........d..dd.....dd..d......c..eeb.
..be.........d....dd.dd....d......c..eb..
..be...c.....d......d......d.....c...eb..
...be..c.....d....dd.dd....d.....c..bb...
...bee..c....d..dd.....dd..d....c..bbb...
....be...c...ddd.........ddd...c...bb....
....bbe...c..d.............d..c...bbb....
.....bbe...cc...............cc...ebb.....
......bbb....cc.................ebb......
.......bbbbf...ccccc..........eebb.......
........bbfff.......c........efbb........
..........bfeee...........eeefff.........
............bbeeeeee.bbbbbebb.f..........
..............bbbbbbebbbbbb..............
....................b....................
"""),
    # glint
    (17, 17, 'pulse', {'c': 'a660ed', 'd': 'd19bff', 'e': 'ffc8ff', 'f': 'fff5ff'}, """
......fe.......
......ff.......
......ff.e.....
.....eff.c.....
....ecfcc.e....
...eccfeccce...
fffffcdedc.....
efffceefeecfffe
....ccdedcfffff
..ec.ecefcce...
......ccf.e....
.....c.ff......
.....e.ff......
.......ff......
.......ef......
"""),
    # aura
    (6, 7, 'pulse', {'b': '694097', 'c': 'a660ed', 'e': 'ffc8ff', 'f': 'fff5ff'}, """
..................b..................
........ff...bbbbbebbbbb..ff.........
........ffbbbebbbb.eeeeebbff.........
.........ffee...........effb.........
........bff.......c......ffbb........
......bbe..........ccccc....bbb......
......be...............cc....eb......
.....bb...cc.............cc...eb.....
....bb...cc...............cc...eb....
...bbb..cc.................cc..ebb...
...be...c...................c...eb...
...be..c........................eb...
..be..cc.........................eb..
..be..c..........................bb..
..be..c..........................bb..
..be..c..........................bb..
ffff..c..........................bb..
ffff.c.........................c.ffff
..bb..........................c..ffff
..bb..........................c..eb..
..bb..........................c..eb..
..bb..........................c..eb..
..be.........................cc..eb..
...be........................c..eb...
...be...c...................c...eb...
...bbe..cc.................cc..bbb...
....be...cc...............cc...bb....
.....be...cc.............cc...bb.....
......be....cc...............eb......
......bbb..f.ccccc..........ebb......
........bbfff.....c.......ffb........
.........bffe...........eeff.........
.........fffbeeeee.bbbbebbbff........
..........f..bbbbbebbbbb...ff........
..................b..................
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
    "v.birth=1.2-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:v.slot<2?1:v.slot<5?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(2)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(1):(3));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.14):(v.role==1?(0.25):(0.48)))-v.j*(v.role==0?(0):(v.role==1?(0):(0.1)));"
    "v.duration=v.role==0?(0.93):(v.role==1?(0.45):(0.46));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=0;"
    "v.y=v.role==0?(0.035):(v.role==1?(1.1):(1.08));"
    "v.z=v.role==0?(4.88):(v.role==1?(4.84):(.68+4.14*v.u));"
    "v.turn=v.role==0?(100*v.u):(v.role==1?(v.u*47):(50*v.u));"
    "v.size=v.show*(v.role==0?(0.75):(v.role==1?(1):(1)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(0);"
    "v.pitch=v.role==0?(88.9):(v.role==1?(0):(0));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:anchor_blink",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/anchor_blink"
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
                "max_lifetime": "1.2-v.emitter_age"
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
