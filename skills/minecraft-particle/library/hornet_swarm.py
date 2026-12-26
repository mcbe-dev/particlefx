"""말벌 떼 · 말벌들이 대상 바깥을 돌다 한 마리씩 파고든 뒤 사방으로 흩어집니다."""
from pixels import sprite, strip

TAGS = ['creature', 'orbit']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.46}
SECONDS = 4.92
COLORS = {'k': '291b25', 'a': '583421', 'b': '965527', 'c': 'e6971e', 'd': 'ffc63d', 'e': 'fff296', 'f': 'fffff5', 'g': '85bcc2', 'x': 'd0eced'}
TILES = [
    (4, 5, """
..d.
.cba
"""),
    (1, 2, """
..gx..gx.
...gxgg..
..kaaka..
.keckdck.
kkdckdcka
.edckcbk.
..akaka..
"""),
    (1, 2, """
.........
..ggxgg..
..kaaka..
.kdckdck.
kkdckdcka
.edckcbk.
..akaka..
"""),
    (1, 4, """
.g..g....
..cka..
.dcabc.
..bab..
"""),
    (3, 5, """
..c...
...a..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.32-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.12+.066*v.j);"
    "v.d=1.68-.034*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.ph=v.a+315*v.u;"
    "v.fly=Math.max(0,(v.u-.72)/.28);"
    "v.r=.97+.14*v.q-.59*Math.pow(Math.max(0,Math.sin(360*(v.u-.19))),4)+.93*v.fly;"
    "v.x=v.r*Math.cos(v.ph);"
    "v.y=.82+.34*Math.sin(v.a+272*v.u)+.11*Math.sin(v.u*1260)+.35*v.fly;"
    "v.z=v.r*Math.sin(v.ph);"
    "v.turn=12*Math.sin(v.ph*2);"
    "v.frame=v.u<.055?0:(v.u<.8?1+Math.mod(Math.floor(v.u*24),2):(v.u<.92?3:4));"
    "v.flip=Math.sin(v.ph)<0?-1:1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.63):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hornet_swarm",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hornet_swarm"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.32-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
