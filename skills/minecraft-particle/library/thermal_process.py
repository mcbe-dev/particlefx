"""용광 분사 · 기존 화염과 연기 텍스처로 불길을 분사합니다."""
from pixels import sprite
from PIL import Image

TAGS = ['burst', 'cloud']
PREVIEW = {'width': 8.0, 'height': 4.45, 'focus_z': 2.793, 'body': True, 'floor': 0, 'every': 2.75}
SECONDS = 5.5
LAYERS = [
    # base_flame
    (21, 20, 'flash', {'b': 'ff2200', 'c': 'ff7c00', 'd': 'ffd31a', 'e': 'fff3b8'}, """
...b..
..bc..
..cb..
..dc..
.cddc.
.dedc.
cdeedc
.cddc.
"""),
    # base_smoke
    (20, 20, 'spark', {'c': '706d72'}, """
...c....
.c..cc..
.ccc.cc.
.ccccccc
c.ccc.cc
cc.ccc..
.cc.c.c.
..cc....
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
                if col==1 and f>0:continue
                if f>2 and (phase if mode=="sweep" else noise) < (0.19,0.49,0.81)[f-3]:
                    continue
                atlas.putpixel((48*col+left+x,48*f+top+y),color)
    # Six stages from the approved smoke texture.
    for f, cells in enumerate([[(0, 4), (0, 5), (1, 1), (1, 2), (1, 3), (1, 5), (1, 6), (2, 2), (2, 3), (2, 4), (2, 6), (2, 7), (3, 0), (3, 2), (3, 3), (3, 4), (3, 5), (3, 7), (4, 1), (4, 3), (4, 4), (4, 5), (4, 6), (5, 1), (5, 2), (5, 3), (5, 5), (6, 2), (6, 3), (6, 4), (6, 6), (7, 3), (7, 4)], [(1, 0), (1, 4), (1, 5), (2, 1), (2, 2), (2, 4), (2, 5), (2, 6), (3, 2), (3, 3), (3, 4), (3, 6), (3, 7), (4, 2), (4, 3), (4, 4), (4, 5), (4, 7), (5, 1), (5, 4), (5, 5), (6, 1), (6, 2), (6, 3), (6, 5)], [(0, 2), (1, 3), (2, 4), (2, 5), (3, 1), (3, 2), (3, 3), (3, 5), (3, 6), (4, 2), (4, 3), (4, 4), (4, 6), (5, 3), (5, 4), (6, 5), (7, 5)], [(1, 6), (2, 3), (2, 4), (3, 3), (3, 4), (3, 5), (4, 2), (4, 3), (4, 5), (4, 6), (5, 2), (7, 4)], [(1, 5), (2, 3), (2, 6), (3, 3), (3, 4), (4, 4), (5, 2), (5, 5)], [(2, 4), (4, 2), (4, 4)]]):
        for x,y in cells:
            atlas.putpixel((68+x,20+48*f+y),(99,94,98,255))
    return atlas


UPDATE = (
    "v.birth=2.584-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*30-0.74));"
    "v.slot=Math.floor(v.id/1);"
    "v.role=v.slot<28?0:v.slot<38?1:1;"
    "v.j=v.slot-(v.role==0?(0):(28));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(28):(10);"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.1):(0.992))-v.j*(v.role==0?(0.045):(0.078));"
    "v.duration=v.role==0?(0.62):(0.83);"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?((0.2+0.92*v.u)*Math.cos(v.j*137)):(1.07*Math.sin(v.j*67));"
    "v.y=v.role==0?(1.12+(0.18+0.75*v.u)*Math.sin(v.j*137)):(1.1+1.42*v.u);"
    "v.z=v.role==0?((1.14+4.6*v.u)-0.56*(1-v.u)):(4.4+v.u);"
    "v.turn=v.role==0?(v.hand*(6+9*v.u)):(v.j*31);"
    "v.size=v.show*(v.role==0?(0.83+0.37*Math.mod(v.j,3)):(1.14+.27*Math.mod(v.j,3)));"
    "v.flip=1;"
    "v.frame=v.role==1?Math.min(5,Math.floor(v.u*6)):v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:thermal_process",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/thermal_process"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.2877
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 30,
                "max_particles": 38
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.584-v.emitter_age"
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
                "rotation": "v.turn"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "1.5*v.size",
                    "1.5*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 96,
                    "texture_height": 288,
                    "uv": [
                        "48*v.role+(v.flip<0?48:0)",
                        "48*v.frame"
                    ],
                    "uv_size": [
                        "48*v.flip",
                        48
                    ]
                }
            }
        }
    }
}
