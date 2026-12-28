"""피안 칼꽃 · 고정한 도신 주위로 꽃잎처럼 교차하는 여섯 칼자국"""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'burst']
PREVIEW = {'width': 6.2, 'height': 4.45, 'focus_z': 1.05, 'body': True, 'floor': 0, 'every': 1.86}
SECONDS = 3.72
LAYERS = [
    # sword
    (20, 13, 'grow', {'a': '721c36', 'b': 'ab203d', 'c': 'e74342', 'd': 'ff7957', 'e': 'ffb685', 'f': 'fff4cf', 'K': '3b2934', 'B': '825138', 'G': 'cd8a39', 'W': 'ffe49a', 'q': '1d2036'}, """
....f....
...efb...
...efb...
...efb...
...efb...
...efb...
...efb...
...efb...
...dfb...
...dfb...
...dfb...
...ceb...
...ceb...
G..ceb..G
WG.bda.GW
.WGGWGGW.
..BBdBB..
...KqK...
...BGB...
...KqK...
...BGB...
....c....
....d....
"""),
    # curl
    (2, 18, 'sweep', {'a': '721c36', 'b': 'ab203d', 'c': 'e74342', 'd': 'ff7957', 'e': 'ffb685', 'f': 'fff4cf'}, """
..................fffffffff.................
..............ffffeeeeeeeeeffff.............
............ffeeeedddddddddeeeeff...........
..........ffeeddddcccccccccddddeeff.........
.........feeddccccbbbbbbbbbccccddeef........
.......ffeddccbbbbaaaaaaaaabbbbccddeff......
......feedccbbaaaaaaaaaaaaaaaaabbccdeef.....
.....feddcbbaa..aa.........aa..aabbcddef....
...ffedccb.a.....................a.bccdeff..
..feedc.b.....cc..cc...cccc..cc.....b.cdeef.
.feddc......cc..cc.........cc..........cddef
fe.....c...................................e
......c.c.....dd..ddddddddd..dd.............
.....c....d.ddbbddbbbbbbbbbddbbdd.d.........
..........bdbb..bb.........bb..bbdbd.d......
...........b.....................b.bdbd.....
....................................b.bd....
.......................................b....
"""),
    # burst
    (10, 10, 'pulse', {'c': 'e74342', 'd': 'ff7957', 'e': 'ffb685', 'f': 'fff4cf'}, """
.............fe..............
.............ff..............
.............ff..............
.............ff..............
..........e..ff..............
..........c..ff..............
...........c.ff..............
...........c.ff......e.......
............cff.e...c........
.........e..cff.c..c.........
..........c.cffc..c..........
........ec.c.fcc.c..ce.......
..........cccfecc.cc.........
ffffffffffffcdedcc...........
effffffffffceefeecffffffffffe
...........ccdedccfffffffffff
.........cc.ccefc.cc.........
.......ec..c.ccf.c..ce.......
..........c..cffc.c..........
.........e..c.ffc..c.........
............c.ffc...c........
...........c..ff.c...e.......
...........c..ff.c...........
...........c..ff..c..........
..........c...ff..e..........
..........e...ff.............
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
    "v.birth=1.69-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:v.slot<7?1:v.slot<8?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(7)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(6):(1));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.13):(v.role==1?(0.42):(1.18)))-v.j*(v.role==0?(0):(v.role==1?(0.13):(0)));"
    "v.duration=v.role==0?(1.42):(v.role==1?(0.33):(0.45));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.role==1?(v.hand*0.09):(0));"
    "v.y=v.role==0?(1.25+0.1*Math.sin(360*v.u)):(v.role==1?(1.3):(1.3));"
    "v.z=v.role==0?(1.71):(v.role==1?(1.67):(1.72));"
    "v.turn=v.role==0?(-10-165*v.e):(v.role==1?(v.j*59):(v.u*47));"
    "v.size=v.show*(v.role==0?(1):(v.role==1?(1.03):(1)));"
    "v.flip=v.role==0?(1):(v.role==1?(v.hand):(1));"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(v.role==0?(0):(v.role==1?(v.hand*28):(0)));"
    "v.pitch=v.role==0?(0):(v.role==1?(v.hand*23):(0));"
    "v.x=v.x*.63;"
    "v.y=1.68+(v.y-1.68)*.63;"
    "v.z=v.z*.63;"
    "v.size=v.size*.63;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:higanbana",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/higanbana"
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
                "max_lifetime": "1.69-v.emitter_age"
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
