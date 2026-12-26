"""과열 해소 · 어깨 양쪽에서 뜨거운 불빛이 사그라지며 하얀 증기가 두 번 빠져나갑니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.98}
SECONDS = 3.96
COLORS = {'k': '372132', 'a': '773027', 'b': 'd15322', 'c': 'ff9929', 'd': 'ffee96', 'e': '949599', 'f': 'c6c8c7', 'g': 'e8e8df', 'x': 'fffef3'}
TILES = [
    (2, 3, """
..dc.
.dcd.
.cbba
..aa.
"""),
    (2, 3, """
..dd.
.dcb.
.ccab
..aa.
"""),
    (1, 2, """
..gf...
.gxgb..
.fgfeb.
..ecba.
..ba...
"""),
    (1, 1, """
...xgg..
..ggxgg.
.gfggffg
gff...ef
fe..eef.
.efeff..
..ee....
"""),
    (1, 2, """
..gg..g.
.gf..ff.
ge......
ef...eg.
..f.fef.
...ee...
"""),
    (1, 2, """
...g...
..f..e.
e......
...f...
.....e.
"""),
    (2, 4, """
..f...
....e.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.84-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.12+.124*v.i);"
    "v.d=.8+.15*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.39+.51*v.e+.23*v.q*v.u);"
    "v.y=1.22+.85*v.u*v.u+.14*v.s;"
    "v.z=-.08+.23*Math.sin(v.a)*v.u;"
    "v.turn=v.hand*(19-75*v.u);"
    "v.frame=v.u<.14?(v.i<3?0:1):(v.u<.25?2:(v.u<.44?3:(v.u<.65?4:(v.u<.85?5:6))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.76+.23*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:vent_cool",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/vent_cool"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.84-v.emitter_age"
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
                    "texture_height": 70,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            }
        }
    }
}
