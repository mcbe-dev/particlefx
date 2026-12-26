"""빙령의 탄막 · 먼저 날아가는 한 발을 따라 보랏빛 냉기탄이 지그재그로 쏟아집니다."""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'drift']
PREVIEW = {'width': 7.43, 'height': 4.45, 'focus_z': 2.514, 'body': True, 'floor': 0, 'every': 2.21}
SECONDS = 4.42
LAYERS = [
    # pearl
    (19, 19, 'pulse', {'a': '345391', 'b': '548de0', 'c': '6bc8ff', 'd': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff'}, """
...c.f.....
..fefeedd..
.fdededddc.
ceefeecdcc.
.fdedddccb.
feeeddccbbb
.edcdccbbb.
.dddccbbba.
.ddccbbbaa.
..ccbbbaa..
.....b.....
"""),
    # snow
    (19, 20, 'flash', {'d': 'a3eeff', 'e': 'cffaff', 'f': 'ffffff'}, """
...d..d...
....dd....
.d..dd..d.
..deffed..
dddffffddd
..deffed..
.d..dd..d.
....dd....
...d..d...
"""),
    # mote
    (22, 22, 'pulse', {'b': '694097', 'c': 'a660ed', 'd': 'd19bff', 'e': 'ffc8ff', 'f': 'fff5ff'}, """
..ec.
.efdc
dfedb
.dcb.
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
                if mode!="flash" and f>2 and (phase if mode=="sweep" else noise) < (0.19,0.49,0.81)[f-3]:
                    continue
                atlas.putpixel((48*col+left+x,48*f+top+y),color)
    return atlas


UPDATE = (
    "v.birth=2.036-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.001));"
    "v.slot=Math.floor(v.id/1);"
    "v.role=v.slot<1?0:v.slot<8?1:v.slot<15?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(8)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(7):(7));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.13):(v.role==1?(0.59):(0.74)))-v.j*(v.role==0?(0):(v.role==1?(0.101):(0.101)));"
    "v.duration=v.role==0?(0.61):(v.role==1?(0.71):(0.63));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.role==1?(v.hand*(.41+.83*v.u)):(v.hand*(.41+.83*v.u)));"
    "v.y=v.role==0?(1.21):(v.role==1?(1.24+.53*Math.sin(290*v.u+v.j*60)):(1.24+.53*Math.sin(290*v.u+v.j*60)));"
    "v.z=.74+4.3*v.u;"
    "v.turn=v.role==0?(0):(v.role==1?(v.hand*240*v.u):(0));"
    "v.size=v.show*(v.role==0?(0.63):(v.role==1?(0.87):(0.97)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:winter_hail",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/winter_hail"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.771
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 45
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.036-v.emitter_age"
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
                    "texture_width": 144,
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
