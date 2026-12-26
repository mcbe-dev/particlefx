"""심지 집게 · 주황빛 불티 네 줄기가 조준점의 모서리를 따라 모인 뒤 타오르며 전방으로 튑니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'glow']
PREVIEW = {'width': 5.01, 'height': 3.85, 'focus_z': 1.37, 'body': True, 'floor': 0, 'every': 1.72}
SECONDS = 3.44
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7'}
TILES = [
    (2, 2, """
.ed.
dcba
bba.
"""),
    (1, 2, """
.eedd.
fe..db
dc..aa
cb...a
"""),
    (1, 2, """
.eee.
eddc.
dc...
b....
"""),
    (2, 3, """
.efc
eca.
"""),
    (3, 3, """
.c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.58-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*20-0.001),0,15);"
    "v.j=Math.floor(v.id/2);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.23+.24*Math.floor(v.j/4));"
    "v.d=0.89;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.l=1-v.u;"
    "v.rad=.08+.56*v.l*v.l;"
    "v.theta=45+90*v.j+80*v.e;"
    "v.x=v.rad*Math.sin(v.theta);"
    "v.y=1.15+v.rad*Math.cos(v.theta);"
    "v.z=1.24+1.58*v.u*v.u*v.u;"
    "v.turn=-v.theta;"
    "v.frame=(v.u<0.12?0:(v.u<0.39?1:(v.u<0.62?2:(v.u<0.84?3:4))));"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.3-.12*Math.floor(v.j/4)):0;"
    "v.axis=v.h-90+(0);"
    "v.pitch=11;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:flare_clutch",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/flare_clutch"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.81
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.58-v.emitter_age"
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
                    "0.25*v.size",
                    "0.25*v.size"
                ],
                "facing_camera_mode": "direction_z",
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
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "-v.side*Math.sin(v.axis)*Math.cos(v.pitch)",
                        "v.side*Math.sin(v.pitch)",
                        "v.side*Math.cos(v.axis)*Math.cos(v.pitch)"
                    ]
                }
            }
        }
    }
}
