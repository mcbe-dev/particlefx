"""별등 · 작은 등불이 피어오르고 빛 테두리가 천천히 회전합니다."""
from pixels import sprite
from PIL import Image

TAGS = ['icon', 'glow']
PREVIEW = {'width': 5.01, 'height': 4.45, 'focus_z': 1.328, 'body': True, 'floor': 0, 'every': 2.71}
SECONDS = 5.42
LAYERS = [
    # lantern
    (19, 17, 'grow', {'b': 'd9864c', 'c': 'f6b766', 'd': 'ffe296', 'e': 'fffbd5', 'f': 'ffffff', 'K': '3b2934', 'B': '825138', 'G': 'cd8a39', 'W': 'ffe49a', 'q': '1d2036', 's': '82869e', 'w': 'ffffff'}, """
....ss....
....sq....
....ss....
..BGWWGB..
.BGGGGGGB.
KKBBBBBBKK
.BdcddcbB.
.BdedddcB.
.BefefdcB.
.BefwfecB.
.BdefedcB.
.BcdedcbB.
KKBBBBBBKK
..KBGGBK..
....GG....
"""),
    # sun
    (11, 11, 'pulse', {'b': 'd9864c', 'c': 'f6b766', 'd': 'ffe296', 'e': 'fffbd5', 'f': 'ffffff', 'B': '825138', 'W': 'ffe49a'}, """
............BBB............
............BWB............
............BfB............
.....B...bbbBWBbbb...B.....
....BBBbbeebBWBeeebbBBB....
...BBfBBe...BWB...bBBfBB...
....BBWBB...BBB...BBWBB....
....bBBWBB....cccBBWBBb....
....bbBBBc.......cBBBeb....
...be..Bc.........cB..eb...
...be..c.....c........eb...
...be..c.....e........bb...
BBBBBBBc....ded.....BBBBBBB
BWfWWWB...ceefeec...BWWWfWB
BBBBBBB.....ded....cBBBBBBB
...bb........e.....c..eb...
...be........c.....c..eb...
...be..Bc.........cB..eb...
....beBBBc.......cBBBbb....
....bBBWBBccc....BBWBBb....
....BBWBB...BBB...BBWBB....
...BBfBBb...BWB...eBBfBB...
....BBBbbeeeBWBbeebbBBB....
.....B...bbbBWBbbb...B.....
............BfB............
............BWB............
............BBB............
"""),
    # dot
    (23, 23, 'pulse', {'b': 'd9864c', 'c': 'f6b766', 'd': 'ffe296', 'e': 'fffbd5'}, """
ed
cb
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
    "v.birth=2.54-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:v.slot<2?1:v.slot<9?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(2)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(1):(7));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.16):(v.role==1?(0.35):(0.49)))-v.j*(v.role==0?(0):(v.role==1?(0):(0.1)));"
    "v.duration=v.role==0?(2.17):(v.role==1?(1.89):(1.39));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.role==1?(0):(0.73*Math.cos(v.a+216*v.u)));"
    "v.y=v.role==0?(1.24+0.1*Math.sin(360*v.u)):(v.role==1?(1.35):(1.07+0.93*v.u+0.18*Math.sin(v.a+360*v.u)));"
    "v.z=v.role==0?(2.54):(v.role==1?(2.61):(2.52+0.73*Math.sin(v.a+216*v.u)));"
    "v.turn=v.role==0?(8*Math.sin(450*v.u)):(v.role==1?(85*v.u):(v.hand*60*v.u));"
    "v.size=v.show*(v.role==0?(1.19):(v.role==1?(1.23):(1)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(0);"
    "v.pitch=0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wizardlamp",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wizardlamp"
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
                "max_lifetime": "2.54-v.emitter_age"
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
