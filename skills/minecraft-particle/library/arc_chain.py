"""Lightning jumps forward through three points. Spawn at the feet and set variable.yaw."""
import math

from pixels import sprite, strip

TAGS = ["trail", "burst", "glow"]
TECHNIQUE = "chain"
PREVIEW = {"focus_z": 2.5, "every": 1.41, "width": 4.9, "height": 3.4, "floor": 0}
SECONDS = 4.23
SIDE = 32
PALETTE = {"w": "fffde0", "a": "83ffff", "b": "369eff", "d": "4754b8", "y": "ffe85e"}

def texture():
    frames = []
    for phase in range(4):
        rows = [["."] * SIDE for _ in range(SIDE)]
        for x in range(SIDE):
            y = 15 + round(math.sin(x * math.pi / 31) * (3.6 * math.sin(x * 0.51 + phase*2) + 2 * math.cos(x * 1.03 + phase)))
            if x in (7, 19):
                for j in range(8):
                    rows[y + (j if x == 7 else -j)][x + j//2 + j%2] = "a" if j < 4 else "b"
            for dy, color in [(-2, "b"), (-1, "a"), (0, "w"), (1, "w"), (2, "b")]:
                rows[y+dy][x] = color
        frames.extend([sprite(rows, PALETTE), sprite([r[::-1] for r in rows], PALETTE)])
    for art in (["....w....","....w....","...awa...","..aywya..","wwwywywww","..aywya..","...awa...","....w....","....w...."],[".w.","awa",".b."]):
        frames.append({(x+16-len(art)//2,y+16-len(art)//2):c for (x,y),c in sprite(art, PALETTE).items()})
    return strip(frames, SIDE, SIDE)


UPDATE = (
    "v.birth = 1.29 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.i = Math.max(0, Math.floor(v.birth * 30 - 0.001));"
    "v.bolt = v.i < 4;"
    "v.node = v.i >= 4 && v.i < 10;"
    "v.j = v.bolt ? Math.floor(v.i / 2) : (v.node ? Math.floor(v.i / 2) - 2 : Math.mod(v.i, 3));"
    "v.back = Math.mod(v.i, 2);"
    "v.sign = 1 - v.back * 2;"
    "v.h = v.heading ?? (90 + (v.yaw??0));"
    "v.a = v.h + (v.j == 0 ? 30 : -30);"
    "v.u = v.t - 0.28 - v.j * 0.18 + (v.node && v.j > 0 ? 0.13 : 0);"
    "v.age = Math.clamp(v.u / 0.67, 0, 1);"
    "v.ray = 360 * v.particle_random_1;"
    "v.r = v.bolt || v.node ? 0 : 0.67 * v.age;"
    "v.x = (v.bolt ? (v.j - 0.5) : v.j - 1) * 1.56;"
    "v.z = v.bolt ? -0.45 : (v.j == 1 ? 0 : -0.90);"
    "v.side = (v.j-0.5)*2;"
    "v.x = (v.linked??0) ? (v.bolt?v.side*v.mid*0.8660254:(v.j-1)*v.distance/2) : v.x;"
    "v.z = (v.linked??0) ? (v.bolt?-v.mid*0.5:(v.j==1?0:-v.distance*0.2886751)) : v.z;"
    "v.x = v.x + ((v.linked??0)?0:3.16);"
    "v.z = v.z + ((v.linked??0)?0:0.66);"
    "v.y = ((v.linked??0)?0:1.24) + (v.bolt || v.node ? 0 : v.age * (v.particle_random_4 * 1.6 - 0.64));"
    "v.s = v.bolt ? (v.u > 0.105 && v.u < 0.39 && Math.abs(v.u - 0.19) > 0.02 ? 0.90 : 0) : (v.node ? 1.72 : 0.77) * Math.clamp(Math.min(v.age * 18, (1 - v.age) * 1.6), 0, 1);"
    "v.tile = v.bolt ? 2 * Math.mod(Math.floor(v.t * 19), 4) + v.back : (v.node ? 8 : 9);"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:arc_chain",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/arc_chain"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": "(v.extra??0)?0.14:0.56"},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 35},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.29 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.x*Math.cos(v.h) - v.z*Math.sin(v.h) + v.r*Math.cos(v.ray)", "v.y", "v.x*Math.sin(v.h) + v.z*Math.cos(v.h) + v.r*Math.sin(v.ray)"],
                "rotation": "0",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["(v.linked??0)&&v.bolt?v.s*v.segment/1.8:v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.bolt ? -v.sign*Math.sin(v.a) : (v.node ? 0 : Math.cos(v.ray))", "v.bolt ? v.sign*0.32 : (v.node ? 0.38*v.sign : 0.72)", "v.bolt ? v.sign*Math.cos(v.a) : (v.node ? v.sign : Math.sin(v.ray))"],
                },
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 10,
                    "uv": ["(v.linked??0)&&v.bolt?(v.back==v.j?32-16*v.segment:0):0", "32 * v.tile"],
                    "uv_size": ["(v.linked??0)&&v.bolt?16*v.segment:32", SIDE],
                },
            },
        },
    },
}
