"""잔향 화살 · 시작 화살과 핵 없이 화살 다섯 발을 바로 연사합니다."""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'magic']
PREVIEW = {'width': 8.43, 'height': 4.45, 'focus_z': 3.004, 'body': True, 'floor': 0, 'every': 1.65}
SECONDS = 3.3
LAYERS = [
    # dart
    (11, 20, 'flash', {'a': '153946', 'b': '115a6a', 'c': '1c9199', 'd': '45dede', 'e': '92ffe4', 'f': 'eaffd5', 'B': '825138', 'W': 'ffe49a', 'w': 'ffffff'}, """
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
    # glint
    (17, 17, 'flash', {'c': 'f59f2e', 'd': 'ffce54', 'e': 'ffed93', 'f': 'fffff0'}, """
......fe.......
......ff.......
.....eff.e.....
...e.cff.c.....
....c.fcc.e....
...eccfecc..ce.
fffffcdedccc...
efffceefeecfffe
....ecdedccffff
.....ccefc.ce..
....c.ccfce....
...e.c.ffe.....
.....e.ff......
.......ff......
.......ef......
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
    "v.birth=1.48-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<5?0:v.slot<10?1:1;"
    "v.j=v.slot-(v.role==0?(0):(5));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=5;"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.14):(0.64))-v.j*(0.15);"
    "v.duration=v.role==0?(0.51):(0.18);"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(v.hand*.34*v.s):(0);"
    "v.y=v.role==0?(1.2):(1.22);"
    "v.z=v.role==0?(.86+4.4*v.u):(6.04);"
    "v.turn=v.role==0?(0):(v.j*39);"
    "v.size=v.show*(v.role==0?(0.88):(1));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(v.role==0?(90+14.4*v.hand*Math.cos(180*v.u)):(0));"
    "v.pitch=v.role==0?(35):(0);"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:echo_arrow",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/echo_arrow"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.021
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 20,
                "max_particles": 20
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.48-v.emitter_age"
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
