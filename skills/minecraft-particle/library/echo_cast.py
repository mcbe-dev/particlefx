"""마력 복창 · 한 문양이 세 겹으로 복제되며 앞으로 메아리칩니다."""
from pixels import sprite
from PIL import Image

TAGS = ['magic', 'trail']
PREVIEW = {'width': 7.25, 'height': 4.45, 'focus_z': 2.425, 'body': True, 'floor': 0, 'every': 2.12}
SECONDS = 4.24
LAYERS = [
    # seal
    (2, 2, 'pulse', {'b': '115a6a', 'c': '1c9199', 'd': '45dede', 'e': '92ffe4', 'f': 'eaffd5', 'B': '825138', 'W': 'ffe49a'}, """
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
    # rune
    (21, 21, 'grow', {'c': '1c9199', 'd': '45dede', 'e': '92ffe4', 'f': 'eaffd5'}, """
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
    "v.birth=1.945-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<3?0:v.slot<6?1:1;"
    "v.j=v.slot-(v.role==0?(0):(3));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=3;"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.14):(0.425))-v.j*(0.39);"
    "v.duration=v.role==0?(0.89):(0.68);"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=0;"
    "v.y=v.role==0?(1.26):(1.25);"
    "v.z=.91+1.68*v.j;"
    "v.turn=v.role==0?(v.hand*90*v.u):(v.hand*30*v.u);"
    "v.size=v.show*(v.role==0?(0.61):(1.19));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(0);"
    "v.pitch=0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:echo_cast",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/echo_cast"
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
                "max_lifetime": "1.945-v.emitter_age"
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
                    "texture_width": 96,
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
