"""영혼 변환 · 마력 입자가 모인 자리에서 영혼 불꽃이 피어납니다."""
# Spawn at the hit. PREVIEW.floor only raises the example above the grid.
from pixels import sprite
from PIL import Image

TAGS = ['magic', 'glow']
PREVIEW = {'width': 4.24, 'height': 4.45, 'focus_z': 0.0, 'body': False, 'floor': 1.09, 'every': 2.3}
SECONDS = 4.6
LAYERS = [
    # dot
    (23, 23, 'pulse', {'b': '115a6a', 'c': '1c9199', 'd': '45dede', 'e': '92ffe4'}, """
ed
cb
"""),
    # flame
    (20, 18, 'grow', {'a': '153946', 'b': '115a6a', 'c': '1c9199', 'd': '45dede', 'e': '92ffe4', 'f': 'eaffd5'}, """
.....d....
....dc....
....ec....
..c.deb...
..edecb...
.defedcb.d
cdeffedcdb
cdefffdedb
bcdfffedcb
.bcdeedcb.
..abccba..
...aaaa...
"""),
    # gem
    (22, 22, 'spark', {'b': '115a6a', 'c': '1c9199', 'd': '45dede', 'e': '92ffe4', 'f': 'eaffd5'}, """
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
    "v.birth=2.127-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*30-0.74));"
    "v.slot=Math.floor(v.id/1);"
    "v.role=v.slot<10?0:v.slot<11?1:v.slot<17?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(10):(11)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(10):(v.role==1?(1):(6));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.09):(v.role==1?(1.07):(1.19)))-v.j*(v.role==0?(0.03333):(v.role==1?(0):(0.03333)));"
    "v.duration=v.role==0?(0.74):(v.role==1?(0.98):(0.71));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(1.24*(1-v.u)*Math.cos(v.a+90*v.u)):(v.role==1?(0):(0.63*Math.cos(v.a+380*v.u)));"
    "v.y=v.role==0?.01+1.24*(1-v.u)*Math.sin(v.a+90*v.u):(v.role==1?.48*v.u:-.09+.94*v.u);"
    "v.z=v.role==0?.02+1.7*(1-v.u):(v.role==1?0:.05+.63*Math.sin(v.a+380*v.u));"
    "v.turn=v.role==0?(v.a+200*v.u):(v.role==1?(0):(v.a+360*v.u));"
    "v.size=v.show*(v.role==0?(1):(v.role==1?(1.41):(1)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:soul_conversion",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/soul_conversion"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.5877
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 30,
                "max_particles": 17
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.127-v.emitter_age"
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
