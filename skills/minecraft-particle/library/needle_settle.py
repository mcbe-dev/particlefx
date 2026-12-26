"""나침반 보정 · 여행자가 나침반을 읽으면 머리 위에서 붉은 바늘이 좌우로 몇 차례 흔들리다 곧게 서며 빛납니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.89}
SECONDS = 3.78
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': 'c22633', 'x': 'ff5953'}
TILES = [
    (7, 8, """
.ee.
.dc.
"""),
    (1, 1, """
................
.....deeeed.....
...eedddddddb...
..eddcbbbbbcdb..
..edbb....bbdb..
.deb........cba.
.dcb..geegg.bba.
.dcbeeedaxg.bba.
.ccbee......bba.
.ccb........bba.
..cbb......bba..
..acbbbbbbbbca..
...abbbbbbbba...
.....aaaaaa.....
................
................
"""),
    (1, 1, """
................
.....deeeed.....
...eedddddddb...
..eddcbbbbbcdb..
..edbb..x.bbdb..
.deb....gx..cba.
.dcb...ee...bba.
.dcb..gda...bba.
.ccb.ee.....bba.
.ccbde......bba.
..cbb......bba..
..acbbbbbbbbca..
...abbbbbbbba...
.....aaaaaa.....
................
................
"""),
    (1, 1, """
................
.....deeeed.....
...eedddddddb...
..eddcbbbbbcdb..
..edbb.x..bbdb..
.deb..xgg...cba.
.dcb..gee...bba.
.dcb...da...bba.
.ccb..ded...bba.
.ccb...d....bba.
..cbb......bba..
..acbbbbbbbbca..
...abbbbbbbba...
.....aaaaaa.....
................
................
"""),
    (1, 1, """
................
.....deeeed.....
...eedddddddb...
..eddcbbbbbcdb..
..edbbx...bbdb..
.deb.xg.....cba.
.dcb..gee...bba.
.dcb...da...bba.
.ccb....ed..bba.
.ccb.....d..bba.
..cbb......bba..
..acbbbbbbbbca..
...abbbbbbbba...
.....aaaaaa.....
................
................
"""),
    (1, 1, """
................
.....deeeed.....
...eedddddddb...
..eddcbbbbbcdb..
..edbb.x..bbdb..
.deb..xgg...cba.
.dcb..gee...bba.
.dcb...da...bba.
.ccb..ded...bba.
.ccb...d....bba.
..cbb......bba..
..acbbbbbbbbca..
...abbbbbbbba...
.....aaaaaa.....
................
................
"""),
    (1, 1, """
............f...
.....deeeedefe..
...eedddddddf...
..eddcbbbbbcdb..
..edbb.x..bbdb..
.deb..xgg...cba.
.dcb..gee...bba.
.dcb...da...bba.
.ccb..ded...bba.
.ccb...d....bba.
..cbb......bba..
..acbbbbbbbbca..
...abbbbbbbba...
.....aaaaaa.....
................
................
"""),
    (1, 1, """
................
.....deeeed.....
...eedddddddb...
..eddcbbbbbcdb..
..edbb.x..bbdb..
.deb..xgg...cba.
.dcb..gee...bba.
.dcb...da...bba.
.ccb..ded...bba.
.ccb...d....bba.
..cbb......bba..
..acbbbbbbbbca..
...abbbbbbbba...
.....aaaaaa.....
................
................
"""),
    (5, 7, """
..e...d.
.a....g.
....c...
"""),
    (7, 8, """
e..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 18, 18)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.55;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=0;"
    "v.y=2.21+.04*v.s;"
    "v.z=0;"
    "v.turn=0;"
    "v.frame=(v.u<0.06?0:(v.u<0.15?1:(v.u<0.23?2:(v.u<0.32?3:(v.u<0.4?4:(v.u<0.56?5:(v.u<0.68?6:(v.u<0.86?7:(v.u<0.95?8:9)))))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.85):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:needle_settle",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/needle_settle"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.75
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
                    "0.5625*v.size",
                    "0.5625*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 18,
                    "texture_height": 180,
                    "uv": [
                        "v.flip<0?18:0",
                        "18*v.frame"
                    ],
                    "uv_size": [
                        "18*v.flip",
                        18
                    ]
                }
            }
        }
    }
}
