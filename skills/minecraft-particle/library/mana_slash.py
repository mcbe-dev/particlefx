"""결정 검기 · 초승달의 볼록한 날을 앞세워 세 겹의 검기가 정면으로 나갑니다."""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'magic']
PREVIEW = {'width': 7.9, 'height': 4.45, 'focus_z': 2.744, 'body': True, 'floor': 0, 'every': 2.11}
SECONDS = 4.22
LAYERS = [
    # crystal
    (2, 13, 'pulse', {'a': '264570', 'b': '227ac3', 'c': '32b9ef', 'd': '78efff', 'e': 'b1ffff', 'f': 'f6ffff'}, """
.....b.................................b.....
.....db...............................bd.....
f.....d...............................d.....f
.......b.............................b.......
.ff....db...........................bd....ff.
..f.....db.........................bd.....f..
...f.....d.........................d.....f...
...f.......b.....................b.......f...
....fe.....db...................bd.....ef....
....ffe.....dbb...............bbd.....eff....
.....ff......ddb.............bdd......ff.....
......fed......dbbb.......bbbd......def......
.......fed......dddb.....bddd......def.......
.......ffedc.......d.....d.......cdeff.......
........ffedc.b...............b.cdeff........
.........ffedccb.............bccdeff.........
..........ffeddcbbbaaaaaaabbbcddeff..........
...........ffeedcccbbbbbbbcccdeeff...........
............fffedddcccccccdddefff............
.............fffeeedddddddeeefff.............
...............ffffeeeeeeeffff...............
................fffffffffffff................
...................fffffff...................
"""),
    # burst
    (10, 10, 'pulse', {'c': '32b9ef', 'd': '78efff', 'e': 'b1ffff', 'f': 'f6ffff'}, """
.............fe..............
.............ff..............
.............ff..............
.............ff..............
.............ff..............
.............ff..............
...........e.ff..............
.......e...c.ff..............
........c...cff..e..e........
.........c..cff..c.c.........
..........c.cff.c.c..........
......ec...c.fc.cc...ce......
........ccc.cfecc.ccc........
fffffffffffccdedcc...........
effffffffffceefeecffffffffffe
..........cccdedccfffffffffff
........ec..ccefc.ccc........
...........c.ccf.c...ce......
..........c.c.ffc.c..........
.........c..c.ffc..c.........
........c...c.ff.c..e........
.......c...c..ff.c...........
......e....c..ff..c..........
..........c...ff..c..........
..........e...ff...c.........
..............ff...e.........
..............ff.............
..............ff.............
..............ef.............
"""),
    # gem
    (22, 22, 'flash', {'b': '227ac3', 'c': '32b9ef', 'd': '78efff', 'e': 'b1ffff', 'f': 'f6ffff'}, """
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
    "v.birth=1.94-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<3?0:v.slot<4?1:v.slot<8?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(3):(4)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(3):(v.role==1?(1):(4));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.125):(v.role==1?(0.94):(0.98)))-v.j*(v.role==0?(0.14):(v.role==1?(0):(0.1)));"
    "v.duration=v.role==0?(0.78):(v.role==1?(0.45):(0.6));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.role==1?(0):(1.25*v.e*Math.cos(v.a)));"
    "v.y=v.role==0?(1.20+0.06*v.s):(v.role==1?(1.17):(1.1+1.25*v.e*Math.sin(v.a)+0.45*v.s));"
    "v.z=v.role==0?(1.04+3.78*v.u):(v.role==1?(5.4):(5.45-0.42*v.u));"
    "v.turn=v.role==0?(180):(v.role==1?(v.u*47):(v.a+180*v.u));"
    "v.size=v.show*(v.role==0?(0.92):(v.role==1?(1):(1)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(0);"
    "v.pitch=v.role==0?(-68):(v.role==1?(0):(0));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mana_slash",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mana_slash"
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
