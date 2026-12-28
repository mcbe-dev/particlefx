"""이계 렌즈 · 수정 렌즈 위에 시야 표식이 겹치고 작은 파편이 바깥으로 흐릅니다."""
# Spawn at the hit. PREVIEW.floor only raises the example above the grid.
from pixels import sprite
from PIL import Image

TAGS = ['icon', 'magic']
PREVIEW = {'width': 4.24, 'height': 4.45, 'focus_z': 0.0, 'body': False, 'floor': 1.37, 'every': 2.22}
SECONDS = 4.44
LAYERS = [
    # gate
    (2, 2, 'pulse', {'b': '115a6a', 'c': '1c9199', 'd': '45dede', 'e': '92ffe4', 'f': 'eaffd5', 'B': '825138', 'W': 'ffe49a'}, """
.....................BBB.....................
.....................BWB.....................
.....................BfB.....................
................bbbbbBWBbbbbb................
..............bbeeeeeBWBeeeeebb..............
.......B....bbeee....BWB....eeebb....B.......
......BBB.bbee.......BBB.......eebb.BBB......
.....BBWBBbee..........ccccc....eebBBWBB.....
......BBfBB.................cc....BBfBB......
.......BBWBB.cc.......e.......cc.BBWBB.......
......bbBBWBB........dfd........BBWBBbb......
......be.BBB........dc.cd........BBB.eb......
.....bee..B........cc.d.cc........B..eeb.....
.....be..c..........dc.cd..........c..eb.....
....be...c...........dfd...........c...eb....
....be..c.............e................eb....
...bee..c..............................eeb...
...be..c................................eb...
...be..c................................eb...
...be..c....e...................e.......eb...
...be..c...dfd.................dfd......eb...
BBBBBBBc..dc.cd...............dc.cd...BBBBBBB
BWfWWWB..cc.d.cc.............cc.d.cc..BWWWfWB
BBBBBBB...dc.cd...............dc.cd..cBBBBBBB
...be......dfd.................dfd...c..eb...
...be.......e...................e....c..eb...
...be................................c..eb...
...be................................c..eb...
...bee..............................c..eeb...
....be................e.............c..eb....
....be...c...........dfd...........c...eb....
.....be..c..........dc.cd..........c..eb.....
.....bee..B........cc.d.cc........B..eeb.....
......be.BBB........dc.cd........BBB.eb......
......bbBBWBB........dfd........BBWBBbb......
.......BBWBB.cc.......e.......cc.BBWBB.......
......BBfBB....cc.................BBfBB......
.....BBWBBbee....ccccc..........eebBBWBB.....
......BBB.bbee.......BBB.......eebb.BBB......
.......B....bbeee....BWB....eeebb....B.......
..............bbeeeeeBWBeeeeebb..............
................bbbbbBWBbbbbb................
.....................BfB.....................
.....................BWB.....................
.....................BBB.....................
"""),
    # eye
    (18, 21, 'grow', {'k': '0a232e', 'a': '153946', 'b': '115a6a', 'c': '1c9199', 'd': '45dede', 'e': '92ffe4', 'f': 'eaffd5', 'w': 'ffffff'}, """
....aaaaa....
..bbddeddbb..
.ceewabaweec.
defwcakawwfed
.cewwakawwec.
..bddbcddbb..
....aaaaa....
"""),
    # gem
    (22, 22, 'flash', {'b': '115a6a', 'c': '1c9199', 'd': '45dede', 'e': '92ffe4', 'f': 'eaffd5'}, """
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
    "v.birth=2.05-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:v.slot<2?1:v.slot<8?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(2)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(1):(6));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.16):(v.role==1?(0.42):(0.87)))-v.j*(v.role==0?(0):(v.role==1?(0):(0.1)));"
    "v.duration=v.role==0?(1.83):(v.role==1?(1.36):(0.6));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.role==1?(0):(1.24*v.e*Math.cos(v.a)));"
    "v.y=v.role==0?0:(v.role==1?-.01:-.18+1.24*v.e*Math.sin(v.a)+.45*v.s);"
    "v.z=v.role==0?0:(v.role==1?-.08:.03-.42*v.u);"
    "v.turn=v.role==0?(-102*v.u):(v.role==1?(8*Math.sin(440*v.u)):(v.a+180*v.u));"
    "v.size=v.show*(v.role==0?(0.88):(v.role==1?(1.55):(1)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(0);"
    "v.pitch=0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:otherworld_lens",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/otherworld_lens"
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
                "max_lifetime": "2.05-v.emitter_age"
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
