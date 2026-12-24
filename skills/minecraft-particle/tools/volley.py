"""Paired attacks in the source-target frame. Each recipe supplies its own sprite and path."""
from pixels import sprite, strip

PREVIEW = {"width": 6.6, "height": 4.5, "floor": 0, "body": True, "focus_z": 2.1, "every": 1.8}


def atlas(rows, colors):
    palette = dict(zip("wdabc", colors))
    frames = [rows, ["..w..", ".bwb.", "bwwwb", ".bwb.", "..w.."], ["ba", "wc"]]
    # A contact star opens, fractures and leaves four detached tips.
    frames.extend([
        ["...w...", "..bwb..", ".bwwwb.", "wwwwwww", ".bwwwb.", "..bwb..", "...w..."],
        ["......b......", "......w......", "..c...w...c..", "...b.awa.b...",
         "....bwwwb....", "...awwwwwa...", "bwwwwwwwwwwwb", "...awwwwwa...", "....bwwwb....",
         "...b.awa.b...", "..c...w...c..", "......w......", "......b......"],
        ["......c......", "......b......", "..a...w...a..", "...w.....w...", "......b......",
         ".............", "cbw.b...b.wbc", ".............", "......b......", "...w.....w...",
         "..a...w...a..", "......b......", "......c......"],
    ])
    cells = []
    for rows in frames:
        dx, dy = (16 - len(rows[0])) // 2, (16 - len(rows)) // 2
        cells.append({(x + dx, y + dy): color for (x, y), color in sprite(rows, palette).items()})
    return strip(cells, 16, 16)


def attack(name, *, spread, rise, lateral, turn, flight, delay=0, trail=0.22):
    # A local cast starts in front of the shoulders. The live driver provides
    # world bearings and a clock for each side, including vertical separation.
    update = (
        "v.live=v.linked??0;"
        "v.birth=(v.live?0.068:1.65)-v.particle_lifetime;"
        "v.idx=Math.floor(v.birth*20-0.001);"
        "v.hand=v.live?v.side:1-2*Math.mod(v.idx,2);"
        "v.part=v.live?v.role:(v.idx<2?0:(v.idx<4?2:1));"
        "v.t=(v.clock??0)+v.birth+v.particle_age;"
        f"v.phase=v.t-0.32-(v.hand<0?{delay}:0);"
        f"v.lag=v.part==1?{trail}*v.particle_random_1:0;"
        f"v.raw=(v.phase-v.lag)/{flight};"
        "v.u=Math.clamp(v.raw,0,1);"
        "v.hit=v.part==2;"
        f"v.end=v.phase-{flight};"
        "v.angle=v.bearing??(90+(v.yaw??0));"
        "v.len=v.distance??4.6;"
        "v.lead=v.live?0:1.6;"
        "v.forward=v.lead+(v.len-v.lead)*v.u;"
        f"v.gap={spread}*(v.live?Math.clamp(v.len/3,0.24,1):1);"
        f"v.cross=v.hand*v.gap*({lateral});"
        f"v.up=(v.live?v.dy*v.u:1.42-0.12*v.u)+({rise});"
        "v.ray=v.particle_random_2*360;"
        "v.r=v.part==1?0.075*v.particle_random_3:0;"
        "v.cross=v.cross+v.r*Math.cos(v.ray);v.up=v.up+v.r*Math.sin(v.ray);"
        "v.show=v.hit?(v.end>=0&&v.end<0.24):(v.raw>=0&&v.raw<1);"
        "v.tile=v.hit?3+Math.min(2,Math.floor(Math.max(0,v.end)*13)):(v.part==0?0:(v.particle_random_1<0.42?1:2));"
        f"v.spin=v.part==0?({turn}):(v.hit?0:v.ray);"
    )
    return {
        "format_version": "1.10.0",
        "particle_effect": {
            "description": {"identifier": "mcfx:" + name, "basic_render_parameters": {
                "material": "particles_alpha", "texture": "textures/particle/mcfx/" + name}},
            "components": {
                "minecraft:emitter_lifetime_once": {"active_time": "(v.linked??0)?0.055:0.56"},
                "minecraft:emitter_rate_steady": {"spawn_rate": "(v.linked??0)?(v.role==1?260:60):120",
                                                  "max_particles": "(v.linked??0)?(v.role==1?14:1):70"},
                "minecraft:emitter_shape_point": {},
                "minecraft:particle_lifetime_expression": {"max_lifetime": "((v.linked??0)?0.068:1.65)-v.emitter_age"},
                "minecraft:particle_initialization": {"per_update_expression": update},
                "minecraft:particle_motion_parametric": {"relative_position": [
                    "v.forward*Math.cos(v.angle)-v.cross*Math.sin(v.angle)", "v.up",
                    "v.forward*Math.sin(v.angle)+v.cross*Math.cos(v.angle)"], "rotation": "v.spin"},
                "minecraft:particle_appearance_billboard": {
                    "size": ["0.5*v.show", "0.5*v.show"], "facing_camera_mode": "lookat_xyz",
                    "uv": {"texture_width": 16, "texture_height": 96, "uv": [0, "16*v.tile"], "uv_size": [16, 16]},
                },
            },
        },
    }
