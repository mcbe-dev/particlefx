"""불씨 튕기기 · 모아 둔 불씨가 손끝에서 한 번 터진 뒤 중앙의 한 점만 빠르게 전방으로 날아갑니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 5.97, 'height': 3.85, 'focus_z': 1.83, 'body': True, 'floor': 0, 'every': 1.49}
SECONDS = 2.98
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7'}
TILES = [
    (2, 3, """
.dc.
cba.
"""),
    (1, 2, """
..ef.
.fefc
edcb.
"""),
    (2, 3, """
.e.d
..b.
"""),
    (2, 2, """
..f.
.fe.
dc..
"""),
    (3, 3, """
.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.35-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(0.37);"
    "v.d=v.j==0?.77:.49;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.jet=Math.max(0,(v.u-.18)/.82);"
    "v.x=v.j==0?.32-.28*v.jet:.32+.37*v.sa*v.jet;"
    "v.y=v.j==0?1.22+.06*v.s:1.22+.26*v.ca*v.jet-.31*v.jet*v.jet;"
    "v.z=1.08+(v.j==0?2.71:.17)*v.jet;"
    "v.turn=v.sa*123*v.jet;"
    "v.frame=v.time<.12?0:(v.time<.21?1:(v.j==0?(v.u<.88?3:4):(v.u<.61?2:4)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1:.73):0;"
    "v.reach=(.67+.33*(v.j==0?v.jet:0));"
    "v.x=v.x*v.reach;"
    "v.y=1.68+(v.y-1.68)*v.reach;"
    "v.z=v.z*v.reach;"
    "v.size=v.size*v.reach;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:finger_snap",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/finger_snap"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.35-v.emitter_age"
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
                    "0.25*v.size",
                    "0.25*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 40,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            }
        }
    }
}
