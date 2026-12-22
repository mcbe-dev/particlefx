"""Glacier lock: jagged blue ice grows from the floor, closes around the target and recedes in reverse order."""
from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 2.8, "height": 2.8, "floor": 0.0, "body": True}
SECONDS = 6.8
SLOTS, RATE = 40, 24

# Each crystal has its own tip, fractures and base. One texel spans 1/30 block.
TALL = """
.......w....
......ww....
.....wwwc...
....wwwwc...
....wwcwl...
...wwccwl...
..wwccwllb..
..wcccwllb..
.wcccwwllb..
.wcccwlllb..
.wcccwlllbm.
.wcclwllbbm.
.wcllwllbbm.
.wlllwllbbm.
.cllcwllbbm.
.clccwllbbm.
.cccclllbbm.
.cccllllbbm.
.cclllllbbm.
.clllllbbbm.
.lclllbblcm.
.lcllbblclm.
.llclblclbm.
.llcllclbbm.
.lllcllbbbm.
.lcccllbbmm.
.cwclllbbmm.
.wclllbbmmm.
.cllllbbmmm.
.llcllbbmmm.
.llcllbbmmw.
.llclbbmmwc.
.lbclbbmwcl.
.lbclbmwclb.
.lbclbwclbb.
.lbbbwclbbm.
.lbbwcclbbm.
.bbwcllbbmm.
.bwclllbbmm.
.bclllbbmmm.
.bclllbbmmw.
.bcllbbmmwc.
wbcllbbmwcl.
wclllbbmclb.
cwclbbmclbb.
lcwlbbmclbm.
blcwlblbbmm.
mblclbbbmml.
mblclbbmmlc.
mmlbbmmmlcl.
mmmbmmmllbb.
dmmmmmlbbbm.
ddmmmmmbbmd.
.ddddmmmmdd.
""".split()
MEDIUM = """
...w........
...ww.......
..wcww......
..wccww.....
..wclcww....
..wcllcww...
..wclllcw...
.wcclllcwb..
.wclllccwb..
.wcllccwlb..
.wllccwllb..
.wlccwlllbm.
.wccwllclbm.
.cwwllcclbm.
.cwllcclbbm.
.cllccllbbm.
.llcclllbbm.
.llclllbbbm.
.llclllbbcm.
.lclllbbcwm.
.clllbbcwcm.
.cllbbcwlbm.
.lclbcwllbm.
.lbccwlbbbm.
.lbcwllbbmm.
.lcwllbbmmw.
.wcllbbmmwc.
.cllbbmmwcl.
.cclbbmwclb.
.lcclmwclbb.
wlbcwwclbbm.
cwlbwclbbmm.
lcwlclbbmmm.
blcllbbmmlw.
mblbbmmlwcl.
mmmbmmlclbm.
.dmmmmmbmm..
..dddmddd...
""".split()
SHORT = """
......w.....
.....ww.....
....wwc.....
...wwclb....
..wwcclb....
..wccllb....
..wclllbm...
.wcllllbb...
.wclllbbl...
.clclbblw...
.llclblwc...
.lclblwcl...
.clblwclb...
.lblwclbb.w.
.blwclbbmwc.
.blclbbmwcb.
.wclbbmwclb.
.cwlbmwclbm.
.lcwmlclbmm.
.blclbbmmlc.
.mblbbmllbm.
..mmmmmmbm..
...dddmdd...
""".split()
PALETTE = {"w": "f4ffff", "c": "a7faff", "l": "59cdf9", "b": "288ddd", "m": "3156ae", "d": "233578"}
WIDTH, HEIGHT = 18, 54


def texture():
    frames = []
    for crystal in (TALL, MEDIUM, SHORT):
        rows = []
        tip = ("..w...", "..wc..", ".wwc..", ".wclb.", ".wclb.", "wcclbm")
        for y, front in enumerate(crystal):
            if y < len(tip):
                side = tip[y]
            elif y >= len(crystal) - 5:
                side = "lcbbmd"
            else:
                side = "cllbmm" if y % 11 < 8 else "wclbbm"
            rows.append(front + side)
        # Mirror the reverse face so the outline stays fixed as the camera passes it.
        back = [row[:12][::-1] + row[12:][::-1] for row in rows]
        frames.extend([sprite(rows, PALETTE), sprite(back, PALETTE)])
    return strip(frames, WIDTH, HEIGHT)


# Keep the birth slot fixed. Replay growth backwards in the original release window.
UPDATE = (
    "v.birth = 3.2 - v.particle_lifetime;"
    "v.remaining = Math.max(0, v.particle_lifetime - v.particle_age);"
    "v.clock = Math.min(v.birth + v.particle_age, v.remaining * 2.1);"
    f"v.slot = Math.clamp(Math.floor(v.birth * {RATE} - 0.001), 0, {SLOTS - 1});"
    "v.i = Math.floor(v.slot / 4);"
    "v.facet = Math.mod(v.slot, 4) >= 2;"
    "v.age = Math.max(0, v.clock - v.i / 6 - (v.facet ? 0.084 : 0));"
    "v.grow = Math.sin(90 * Math.min(1, v.age * 3.8));"
    "v.angle = 18 + v.i * 108 + 12 + v.emitter_random_1 * 36;"
    "v.tilt = -0.55 + 0.72 * v.grow + 0.07 * Math.sin(v.i * 106);"
    "v.radius = 0.68 + 0.13 * (1 - v.grow);"
    "v.kind = Math.abs(Math.mod(v.i + 2, 4) - 2);"
    "v.rows = Math.round(v.grow * (v.kind == 0 ? 54 : (v.kind == 1 ? 38 : 23)));"
    "v.height = v.rows / 60;"
    "v.cut = v.angle + (v.facet ? 90 : 0);"
    "v.cols = v.facet ? 6 : 12;"
    "v.face = Math.mod(v.slot, 2) == 0 ? 1 : -1;"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:glacier_lock",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/glacier_lock"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": SLOTS / RATE},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE * 2, "max_particles": SLOTS * 2},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.radius * Math.cos(v.angle)", "v.height",
                                      "v.radius * Math.sin(v.angle)"],
                "rotation": "v.face * (v.facet ? 56 * v.tilt : 0)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.cols / 60", "v.height"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.face * Math.cos(v.cut)", "v.face * (v.facet ? 0 : v.tilt)", "v.face * Math.sin(v.cut)"],
                },
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * 6,
                    "uv": ["v.facet ? 12 : 0", "54 * (2 * v.kind + (v.face < 0 ? 1 : 0))"],
                    "uv_size": ["v.cols", "Math.max(1, v.rows)"],
                },
            },
        },
    },
}
