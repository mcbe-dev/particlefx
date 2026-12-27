"""계약 파기 · 가슴 앞에서 한 장의 계약서가 위에서 아래로 찢어지고, 양쪽 종잇장 사이로 작은 조각이 흩날립니다."""
from pixels import sprite, strip

TAGS = ["burst", "drift"]
PREVIEW = {"width": 3.95, "height": 3.85, "focus_z": 0.0, "body": True, "floor": 0, "every": 2.26}
SECONDS = 4.52

COLORS = {
    "k": "59403b", "a": "8e6144", "b": "c99559", "c": "e9bd78",
    "d": "f7d998", "e": "fff0bf", "f": "fff9dd", "r": "9d3434",
    "s": "ca4731", "t": "ff995b",
}
PAGE = (
    ".bccdeeeeec.",
    "cfefeeeeeeeb",
    "beeaaaeaaedb",
    "cedeeeeeeedb",
    "bekaaaebeedc",
    "cedeeedeeecb",
    "beekabedssdb",
    "cddeeeetsrrb",
    "bcccddcdrrcb",
    ".aabbbaabaa.",
)
RIP = (6, 6, 5, 6, 7, 6, 6, 5, 5, 6)


def texture():
    frames = []
    # A single surface holds both edges together until the last fibre tears.
    for rows in (0, 2, 4, 7, 10):
        image = {}
        for (x, y), color in sprite(PAGE, COLORS).items():
            cut = RIP[y]
            if y < rows:
                if x == cut:
                    continue
                if x == cut - 1:
                    color = (255, 249, 221, 255)
                if x == cut + 1:
                    color = (233, 189, 120, 255)
            image[x + 2, y + 3] = color
        frames.append(image)

    # Recenter the two complementary masks around their own pivots.
    for right in (False, True):
        half = {(x + (-3 if right else 3), y): color
                for (x, y), color in frames[4].items() if (x - 2 > RIP[y - 3]) == right}
        for cutoff in (0, 3, 6, 9, 12):
            frames.append({(x, y): color for (x, y), color in half.items()
                           if y - 3 + (x * 3 + y * 2) % 5 >= cutoff})

    for piece in (("ef.", "dc.", ".a."), (".c", "de", ".b"), ("ec", "b."), ("f",)):
        frames.append({(x + 7, y + 7): color for (x, y), color in sprite(piece, COLORS).items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.birth=2.12-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*20-.001),0,15);"
    "v.face=1-2*Math.mod(v.id,2);"
    "v.j=Math.floor(v.id/2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.side=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(v.j*7,11)/10;"
    "v.lift=Math.clamp((v.t-.055)*4.4,0,1);"
    "v.split=Math.clamp((v.t-.53)/.34,0,1);"
    "v.pull=1-(1-v.split)*(1-v.split);"
    "v.age=Math.max(0,v.t-.53);"
    "v.fall=Math.max(0,v.age-.23);"
    "v.scrap=v.j>=3;"
    "v.start=.53+.086*(v.j-3);"
    "v.u=Math.clamp((v.t-v.start)/(.67+.27*v.q),0,1);"
    "v.phase=137*v.j+430*v.u;"
    "v.dx=v.j==0?0:v.side*(.1640625+.23*v.pull+.042*Math.sin(510*v.fall));"
    "v.x=v.scrap?v.side*(.04+(.21+.26*v.q)*v.u+.061*Math.sin(v.phase)):-v.dx;"
    "v.y=v.scrap?1.31+.145*Math.sin(v.u*200)-.89*v.u*v.u-.13*v.q:1.30-.115*(1-v.lift)*(1-v.lift)+.09*v.pull-1.37*v.fall*v.fall;"
    "v.z=v.scrap?.86+.13*v.q+.085*Math.cos(v.phase):.84+.085*v.pull+.046*Math.sin(460*v.fall);"
    "v.turn=v.scrap?v.side*(38+254*v.u):v.j==0?0:v.side*(14*v.pull-58*v.fall);"
    "v.tilt=v.scrap?33*Math.sin(v.phase):24-20*v.pull+31*Math.sin(410*v.fall);"
    "v.open=v.t<.32?0:(v.t<.38?1:(v.t<.43?2:(v.t<.48?3:4)));"
    "v.torn=5+5*(v.j-1)+Math.clamp(Math.floor((v.age-.42)*10),0,4);"
    "v.chip=15+Math.min(3,Math.floor(v.u*4));"
    "v.frame=v.scrap?v.chip:(v.j==0?v.open:v.torn);"
    "v.show=v.scrap?(v.t>=v.start&&v.u<1):(v.j==0?(v.t>=.11&&v.t<.53):(v.t>=.53&&v.age<.92));"
    "v.size=v.show?.4375:0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:paper_tear",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/paper_tear"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": .813},
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 48},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "2.12-v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    "v.z*Math.cos(v.h)-v.x*Math.sin(v.h)",
                    "v.y",
                    "v.z*Math.sin(v.h)+v.x*Math.cos(v.h)"
                ],
                "rotation": "v.face*v.turn"
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.size", "v.size"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "v.face*Math.cos(v.h)*Math.cos(v.tilt)",
                        "v.face*Math.sin(v.tilt)",
                        "v.face*Math.sin(v.h)*Math.cos(v.tilt)"
                    ]
                },
                "uv": {
                    "texture_width": 16,
                    "texture_height": 304,
                    "uv": ["v.face<0?16:0", "16*v.frame"],
                    "uv_size": ["16*v.face", 16]
                }
            }
        }
    }
}
