"""정교한 절개 · 붉은 타게팅 표식만 남겼습니다."""
# Spawn at the hit. PREVIEW.floor only raises the example above the grid.
from pixels import sprite
from PIL import Image

TAGS = ['magic', 'icon']
PREVIEW = {'width': 4.24, 'height': 4.45, 'focus_z': 0.0, 'body': False, 'floor': 1.12, 'every': 1.29}
SECONDS = 2.58
LAYERS = [
    # reticle
    (10, 10, 'grow', {'b': 'ab203d', 'c': 'e74342', 'e': 'ffb685', 'f': 'fff4cf'}, """
.............ff..............
.............ff..............
.............ff..............
.............ff..............
.............ff..............
..........bbbffbbbb..........
........bbeebffeeeebb........
.......bbee..ff...bbbb.......
......bbe....ff.....ebb......
......bb.....ffccc...eb......
.....beb..c.......c..eeb.....
.....be..c............eb.....
.....be..c............bb.....
ffffffffff...ff.......bb.....
ffffffffff...ff....ffffffffff
.....bb............ffffffffff
.....bb............c..eb.....
.....be............c..eb.....
.....bee..c.......c..beb.....
......be...cccff.....bb......
......bbe.....ff....ebb......
.......bbbb...ff..eebb.......
........bbeeeeffbeebb........
..........bbbbffbbb..........
..............ff.............
..............ff.............
..............ff.............
..............ff.............
..............ff.............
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
    "v.birth=1.12-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.74));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<1?0:0;"
    "v.j=v.slot-(0);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=1;"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(0.14)-v.j*(0);"
    "v.duration=0.92;"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=0;"
    "v.y=0.1*Math.sin(360*v.u);"
    "v.z=0;"
    "v.turn=48*v.u;"
    "v.size=v.show*(0.72);"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(0);"
    "v.pitch=0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:precision_jack",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/precision_jack"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.121
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 20,
                "max_particles": 2
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.12-v.emitter_age"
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
                    "texture_width": 48,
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
