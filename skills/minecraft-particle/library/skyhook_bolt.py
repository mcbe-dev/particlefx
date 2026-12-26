"""공중 구속살 · 적중 위치에서 세 겹의 고리와 금빛 표시가 솟습니다."""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'magic']
PREVIEW = {'width': 4.7, 'height': 4.45, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.71}
SECONDS = 3.42
LAYERS = [
    # halo
    (9, 9, 'pulse', {'b': '8a6ed3', 'c': 'b39cfd', 'e': 'fff2a6', 'f': 'ffffff'}, """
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
    # arrowhead
    (18, 21, 'grow', {'b': 'c56929', 'c': 'f59f2e', 'e': 'ffed93', 'f': 'fffff0'}, """
.....ff.....
....feef....
...febcef...
..feb..cef..
.feb....cef.
fecc....ccef
.c........c.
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
                if mode!="flash" and f>2 and (phase if mode=="sweep" else noise) < (0.19,0.49,0.81)[f-3]:
                    continue
                atlas.putpixel((48*col+left+x,48*f+top+y),color)
    return atlas


UPDATE = (
    "v.birth=1.54-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*30-0.001));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<3?0:v.slot<5?1:1;"
    "v.j=v.slot-(v.role==0?(0):(3));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(3):(2);"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.12):(0.292))-v.j*(0.14);"
    "v.duration=v.role==0?(1.08):(0.67);"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=0;"
    "v.y=v.role==0?(.23+2.23*v.e):(.73+1.91*v.e);"
    "v.z=0;"
    "v.turn=0;"
    "v.size=v.show*(v.role==0?(0.57):(0.71));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(0);"
    "v.pitch=v.role==0?(83):(0);"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:skyhook_bolt",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/skyhook_bolt"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.3543
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 20
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.54-v.emitter_age"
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
