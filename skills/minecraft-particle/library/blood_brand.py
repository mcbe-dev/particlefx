"""핏빛 낙인 · 붉은 낙인 문양만 남겼습니다."""
# Spawn at the hit. PREVIEW.floor only raises the example above the grid.
from pixels import sprite
from PIL import Image

TAGS = ['magic']
PREVIEW = {'width': 4.24, 'height': 4.45, 'focus_z': 0.0, 'body': False, 'floor': 1.24, 'every': 1.6}
SECONDS = 3.2
LAYERS = [
    # trap
    (4, 4, 'pulse', {'b': 'ab203d', 'c': 'e74342', 'd': 'ff7957', 'e': 'ffb685', 'f': 'fff4cf'}, """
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
    "v.birth=1.43-v.particle_lifetime;"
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
    "v.time=v.t-(0.13)-v.j*(0);"
    "v.duration=1.24;"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=0;"
    "v.y=0;"
    "v.z=0;"
    "v.turn=45*(1-v.e);"
    "v.size=v.show*(0.62);"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(0);"
    "v.pitch=0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:blood_brand",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/blood_brand"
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
                "max_lifetime": "1.43-v.emitter_age"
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
