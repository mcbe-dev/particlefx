"""홍옥 가시길 · 발 앞에서 좌우로 엇갈려 솟는 가시가 전방을 따라 한 줄씩 부서집니다."""
from pixels import sprite
from PIL import Image

TAGS = ['trail', 'structure']
PREVIEW = {'width': 6.7, 'height': 4.45, 'focus_z': 2.156, 'body': True, 'floor': 0, 'every': 1.88}
SECONDS = 3.76
LAYERS = [
    # spine
    (23, 18, 'grow', {'a': '721c36', 'b': 'ab203d', 'c': 'e74342', 'd': 'ff7957', 'e': 'ffb685', 'f': 'fff4cf'}, """
..e.
.efd
.efd
cefd
dfec
deec
edec
eddb
ddcb
dcb.
.ca.
.b..
"""),
    # chip
    (23, 23, 'pulse', {'b': 'ab203d', 'c': 'e74342', 'd': 'ff7957', 'e': 'ffb685'}, """
.ed
ecb
.b.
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
    "v.birth=1.705-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*30-0.001));"
    "v.slot=Math.floor(v.id/2);"
    "v.role=v.slot<12?0:v.slot<18?1:1;"
    "v.j=v.slot-(v.role==0?(0):(12));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(12):(6);"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.11):(1.03))-v.j*(v.role==0?(0.066):(0.039));"
    "v.duration=v.role==0?(0.61):(0.42);"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(v.hand*.31):(v.hand*(.28+.31*v.e));"
    "v.y=v.role==0?(.37+.08*v.s):(.65+.41*v.s);"
    "v.z=v.role==0?(.65+.33*v.j):(3.6+.39*v.e);"
    "v.turn=v.role==0?(-v.hand*21):(v.j*33);"
    "v.size=v.show*(v.role==0?(1.09):(0.91));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
    "v.axis=v.h-90+(v.hand*37);"
    "v.pitch=v.role==0?(14):(0);"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ruby_quills",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ruby_quills"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.221
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 72
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.705-v.emitter_age"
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
