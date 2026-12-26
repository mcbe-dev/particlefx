"""상처 봉합 · 두 줄의 빛이 몸통을 대칭으로 감싸며 올라와 가슴 중앙에서 만납니다."""
from pixels import sprite
from PIL import Image

TAGS = ['orbit', 'glow']
PREVIEW = {'width': 4.7, 'height': 4.45, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.95}
SECONDS = 3.9
LAYERS = [
    # silk
    (23, 23, 'pulse', {'c': '1c9199', 'd': '45dede', 'e': '92ffe4', 'f': 'eaffd5'}, """
.f.
dfe
.c.
"""),
    # silk
    (23, 23, 'pulse', {'c': '2fc890', 'd': '7df7b4', 'e': 'c4ffd2', 'f': 'f4ffdd'}, """
.f.
dfe
.c.
"""),
    # spark
    (21, 21, 'pulse', {'c': '2fc890', 'd': '7df7b4', 'e': 'c4ffd2', 'f': 'f4ffdd'}, """
...c...
...e...
..ded..
ceefeec
..ded..
...e...
...c...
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
    "v.birth=1.785-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.001));"
    # Interleave the two colors so every pair can start at the same time.
    "v.role=v.id<14?Math.mod(v.id,2):2;"
    "v.j=Math.floor(v.id/2);"
    "v.sign=v.role==0?-1:1;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==2?1.34:(.21+.082*v.j));"
    "v.duration=v.role==2?0.39:.97;"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    # Opposite sides of the body for one turn. Both arcs then close on the chest.
    "v.phase=450*v.u;"
    "v.close=Math.max(0,5*v.u-4);"
    "v.x=v.role==2?0:v.sign*(.69-.15*v.u)*Math.cos(v.phase);"
    "v.y=v.role==2?1.16:.37+.79*v.u;"
    "v.z=v.role==2?0.17:((v.u<.8?v.sign:1)*(.48-.22*v.u-.09*v.close)*Math.sin(v.phase));"
    "v.turn=0;"
    "v.size=v.show*(v.role==0?(1.03):(v.role==1?(1.03):(1.08)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mercy_stitch",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mercy_stitch"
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
                "max_lifetime": "1.785-v.emitter_age"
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
