"""가루눈 파묻힘 · 발목 주변으로 밀린 가루눈이 무릎까지 차오릅니다. 발을 빼면 눈더미가 바깥으로 무너집니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.53}
SECONDS = 5.06
COLORS = {'k': '324462', 'a': '617c9b', 'b': '82a2c3', 'c': '97bddd', 'd': 'bfe1f2', 'e': 'd7f6ff', 'f': 'ffffff'}
TILES = [
    (2, 4, """
.edd.
cbba
"""),
    (1, 3, """
.edfed.
efeeded
ccbbbca
"""),
    (1, 3, """
..fffe.
effedfd
ddceedd
.cc.baa
"""),
    (2, 3, """
.e..f.
dc..ec
.b.caa
"""),
    (1, 4, """
e...d..
..c...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.41-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,10);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.123+.067*v.j);"
    "v.d=2.06-.067*v.j;"
    "v.rise=Math.clamp((v.t-.37)/.63,0,1);"
    "v.fall=Math.clamp((v.t-1.38)/.71,0,1);"
    "v.rad=.337+.087*v.q+.38*v.fall;"
    "v.x=v.rad*Math.cos(v.a);"
    "v.y=.083+(.28+.22*v.r)*v.rise*(1-v.fall)+.116*Math.sin(180*v.fall);"
    "v.z=v.rad*Math.sin(v.a);"
    "v.turn=v.hand*33*v.fall;"
    "v.frame=v.t<.53?0:(v.t<.84?1:(v.t<1.43?2:(v.t<1.81?3:4)));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.94+.25*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:powder_trench",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/powder_trench"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.573
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 33
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.41-v.emitter_age"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 50,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
