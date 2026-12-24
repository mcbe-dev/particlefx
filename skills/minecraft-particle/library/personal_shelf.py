"""별빛 보관함 · 바닥의 마법진 위로 봉인 띠와 문자가 회전합니다."""
from pixels import sprite
from PIL import Image

TAGS = ['magic', 'orbit']
PREVIEW = {'width': 5.0, 'height': 4.45, 'focus_z': 1.323, 'body': True, 'floor': 0, 'every': 2.11}
SECONDS = 4.22
LAYERS = [
    # dial
    (2, 2, 'pulse', {'b': '694097', 'c': 'a660ed', 'd': 'd19bff', 'e': 'ffc8ff', 'f': 'fff5ff', 'B': '825138', 'W': 'ffe49a'}, """
.....................BBB.....................
.....................BWB.....................
............B........BfB........B............
...........BBB..bbbbbBWBbbbbb..BBB...........
..........BWBBbbebbbbBWBeeeeebbBWBB..........
...........BfBBee....BWB....eeBWfB...........
..........bBWBB......BBB......BWBBb..........
.........bbeBWBB.......ccccc.BWBBbbb.........
........bbe.BBB.............ccBBB.bbb........
.......bbe...Bc...............cB...ebb.......
....B.bbb...c....e.........e....c...ebb.B....
...BBBBb...c....dfd.......dfd....c...eBBWB...
..BBWfBB..c....dc.cd.....dc.cd....c..BWfBBB..
....BWWBBB....cc.d.cc...cc.d.cc....BBWBBB....
....bBBWBc.....dc.cd.....dc.cd.....cBBBBb....
....be.Bc.......dfd.......dfd........B.eb....
...bee..c........e.........e...........eeb...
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
...bee...........e.........e........c..eeb...
....be.B........dfd.......dfd.......cB.eb....
....bBBWBc.....dc.cd.....dc.cd.....cBWBBb....
....BWWBBB....cc.d.cc...cc.d.cc....BBBWWB....
..BBWfBB..c....dc.cd.....dc.cd....c..BBfWBB..
...BBBBe...c....dfd.......dfd....c...bBBBB...
....B.bbe...c....e.........e....c...bbb.B....
.......bbe...Bc...............cB...ebb.......
........bbb.BBBcc.............BBB.ebb........
.........bbbBBWB.ccccc.......BWBBebb.........
..........bBBWB......BBB......BWBBb..........
...........BfWBee....BWB....eeBWfB...........
..........BBWBbbeeeeeBWBbbbbebbBWBB..........
...........BBB..bbbbbBWBbbbbb..BBB...........
............B........BfB........B............
.....................BWB.....................
.....................BBB.....................
"""),
    # halo
    (9, 9, 'grow', {'b': '694097', 'c': 'a660ed', 'e': 'ffc8ff', 'f': 'fff5ff'}, """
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
    # rune
    (21, 21, 'pulse', {'c': 'a660ed', 'd': 'd19bff', 'e': 'ffc8ff', 'f': 'fff5ff'}, """
...e...
..dfd..
.dc.cd.
cc.d.cc
.dc.cd.
..dfd..
...e...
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
    "v.birth=1.94-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:v.slot<2?1:v.slot<6?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(2)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(1):(4));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.13):(v.role==1?(0.41):(0.55)))-v.j*(v.role==0?(0):(v.role==1?(0):(0.1)));"
    "v.duration=v.role==0?(1.5):(v.role==1?(1.47):(1));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.role==1?(0):(1.14*Math.cos(v.a+180*v.u)));"
    "v.y=v.role==0?(0.035):(v.role==1?(0.58+0.74*v.s):(0.6+0.55*v.u+0.18*Math.sin(v.a+360*v.u)));"
    "v.z=v.role==0?(2.55):(v.role==1?(2.55):(2.55+1.14*Math.sin(v.a+180*v.u)));"
    "v.turn=v.role==0?(100*v.u):(v.role==1?(-198*v.u):(v.hand*60*v.u));"
    "v.size=v.show*(1);"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(0);"
    "v.pitch=v.role==0?(88.9):(v.role==1?(72):(0));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:personal_shelf",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/personal_shelf"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.621
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 20,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.94-v.emitter_age"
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
