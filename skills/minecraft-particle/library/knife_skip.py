"""옆걸음 흘리기 · 오른쪽으로 기울어지는 칼자국이 몸 앞을 스치고 옆에 남은 잔상부터 짧게 끊어집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'magic']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.6, 'body': True, 'floor': 0, 'every': 1.4}
SECONDS = 2.8
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff'}
TILES = [
    (4, 1, """
....f
....f
...ef
.....
.....
.....
.....
.....
.....
.....
.....
"""),
    (4, 1, """
....f
....f
...ef
...f.
..ef.
..fc.
.de..
.....
.....
.....
.....
"""),
    (4, 1, """
....f
....f
...ef
...f.
..ef.
..fc.
.de..
.ec..
.d...
dc...
c....
"""),
    (4, 1, """
.....
.....
...ef
...f.
..ef.
..fc.
.de..
.ec..
.d...
dc...
c....
"""),
    (4, 1, """
.....
.....
.....
.....
.....
.....
.de..
.ec..
.d...
dc...
c....
"""),
    (4, 1, """
.....
.....
.....
.....
.....
.....
.....
.....
.....
dc...
c....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.birth=1.26-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.j=Math.floor(v.id/2);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.12+.105*v.j);"
    "v.d=0.51;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=-.71+.34*v.j+.28*v.e;"
    "v.y=1.17-.13*v.j+.18*v.u;"
    "v.z=.68+.29*v.s+.095*v.j;"
    "v.turn=29-50*v.u;"
    "v.frame=(v.u<0.09?0:(v.u<0.18?1:(v.u<0.49?2:(v.u<0.65?3:(v.u<0.86?4:5)))));"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.4-.12*v.j):0;"
    "v.axis=v.h-90+(22);"
    "v.pitch=-11;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:knife_skip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/knife_skip"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.51
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.26-v.emitter_age"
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
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 84,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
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
