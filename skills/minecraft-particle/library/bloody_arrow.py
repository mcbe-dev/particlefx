"""혈구 회수 · 붉은 화살이 직선으로 날아가고 적중 지점에서 혈구가 돌아옵니다."""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'burst']
PREVIEW = {'width': 8.1, 'height': 4.45, 'focus_z': 2.842, 'body': True, 'floor': 0, 'every': 2.79}
SECONDS = 5.58
LAYERS = [
    # dart
    (11, 20, 'flash', {'a': '721c36', 'b': 'ab203d', 'c': 'e74342', 'd': 'ff7957', 'e': 'ffb685', 'f': 'fff4cf', 'B': '825138', 'W': 'ffe49a', 'w': 'ffffff'}, """
.....................f....
ffec.................ef...
.eedc...............cdef..
..ddd...............cdeef.
.wffffWWWWWWWWWWWWWWfffffw
..babBBBBBBBBBBBBBBBcdeef.
.ccc................cdef..
edbc.................ef...
.....................f....
"""),
    # hit
    (13, 13, 'pulse', {'c': 'e74342', 'd': 'ff7957', 'e': 'ffb685', 'f': 'fff4cf'}, """
..........fe...........
..........ff...........
..........ff...........
..........ff..e........
..........ff..c........
.........eff.c.........
.........cff.c.........
.......e..ff.c.........
........c.fcc.e..ce....
.....ec..cfecc.cc......
fffffffcccdedcc........
efffffffceefeecfffffffe
.........cdedccffffffff
.......ecccefc.ce......
........e.ccfcc........
..........cffe.c.......
.........c.ff...e......
.........e.ff..........
...........ff..........
...........ff..........
...........ff..........
...........ff..........
...........ef..........
"""),
    # blood
    (21, 20, 'pulse', {'a': '721c36', 'b': 'ab203d', 'c': 'e74342', 'd': 'ff7957', 'e': 'ffb685', 'f': 'fff4cf'}, """
...d...
..dec..
..dec..
.defdc.
bddfdda
bddddcb
.bcccb.
..aaa..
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
    "v.birth=2.62-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:v.slot<2?1:v.slot<11?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(2)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(1):(9));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.14):(v.role==1?(0.65):(0.72)))-v.j*(v.role==0?(0):(v.role==1?(0):(0.1)));"
    "v.duration=v.role==0?(0.53):(v.role==1?(0.45):(1.04));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.role==1?(0):(1.75*v.s*Math.cos(v.a)));"
    "v.y=v.role==0?(1.25):(v.role==1?(1.25):(1.1+v.s*(0.3+Math.sin(v.a))));"
    "v.z=v.role==0?(0.85+4.22*v.u):(v.role==1?(5.8):(5.8-5.47*v.u*v.u));"
    "v.turn=v.role==0?(0):(v.role==1?(v.u*47):(30*v.hand));"
    "v.size=v.show*(v.role==0?(0.87):(v.role==1?(1):(0.78)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(v.role==0?(90):(v.role==1?(0):(v.hand*24)));"
    "v.pitch=v.role==0?(43):(v.role==1?(0):(0));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bloody_arrow",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bloody_arrow"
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
                "max_lifetime": "2.62-v.emitter_age"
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
