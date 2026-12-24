"""A violet bolt charges inside a four-point seal, then bursts into amethyst chips. Supply variable.yaw at the feet."""
import math

from pixels import sprite, strip

TAGS = ["magic", "trail", "burst"]
TECHNIQUE = "path"
PREVIEW = {"every": 1.82, "width": 7.1, "height": 3.7, "floor": 0, "body": True}
SECONDS = 5.46
SIDE = 32
PALETTE = {"w": "fff3ed", "a": "e6bdff", "p": "c56dfa", "v": "893bd1", "d": "452683", "b": "74f3e9"}

def texture():
    frames = []
    rows = []
    for y in range(SIDE):
        row = ""
        for x in range(SIDE):
            dx, dy = abs(x - 15.5), abs(y - 15.5)
            lo, hi = min(dx,dy), max(dx,dy)
            r = math.hypot(dx,dy)
            c = "."
            if abs(hi-12) + lo < 3.5:
                c = "w" if lo < 1 else "p"
            elif 10 <= r < 11.5 and lo > 2:
                c = "v" if hi > 9 else "a"
            elif 8 <= lo < 10 and hi < 11:
                c = "b"
            elif hi + lo == 8:
                c = "p"
            row += c
        rows.append(row)
    frames.append(sprite(rows, PALETTE))
    for art in (["...ppp...", "..paawp..", ".pawwwap.", "pawwwwwap", "pwwwwwwwp", "vawwwwwav", ".vpawapv.", "..vpppv..", "...vvv..."],
                [".a.", "awa", ".v."], [".ap", "apv", "vd."], ["..b..", ".bwb.", "bwwwb", ".bwb.", "..b.."], [".p", "vd"]):
        offset = (SIDE - len(art)) // 2
        frames.append({(x+offset, y+offset):c for (x,y),c in sprite(art, PALETTE).items()})
    return strip(frames, SIDE, SIDE)


UPDATE = (
    "v.birth = 1.7 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.i = Math.max(0, Math.floor(v.birth * 30 - 0.001));"
    "v.a = 90 + (v.yaw ?? 0);"
    "v.seal = v.i < 2;"
    "v.orb = v.i >= 2 && v.i < 6;"
    "v.sign = 1 - 2*Math.mod(v.i, 2);"
    "v.u = Math.clamp((v.t - 0.62) / 0.40, 0, 1);"
    "v.p = Math.clamp((v.t - 1.02) / 0.58, 0, 1);"
    "v.ray = v.particle_random_1 * 360 + Math.min(v.t, 1.02)*330;"
    "v.lag = v.orb || v.seal ? 0 : v.particle_random_3 * 0.33 * Math.sin(180*v.u);"
    "v.r = v.orb || v.seal ? 0 : 0.62 * Math.clamp((0.65-v.t)*2.2,0,1) + 0.14*Math.sin(180*v.u) + v.p*(0.37+0.56*v.particle_random_4);"
    "v.x = (v.linked??0) ? (v.seal ? 0.29 : v.distance*(v.u-v.lag)) : (v.seal ? 1.20 : 0.91 + 1.94 * (v.u - v.lag)) + v.p * (v.particle_random_2 - 0.73);"
    "v.z = ((v.linked??0)?0:0.24*(1-v.u)) + v.r*Math.cos(v.ray);"
    "v.y = ((v.linked??0) ? (v.seal?0:v.dy*v.u) : 1.41 + 0.10*v.u) + v.r*Math.sin(v.ray) - v.p*v.p*0.45;"
    "v.s = v.seal ? 0.42 * Math.clamp(Math.min((v.t-0.07)*5, (0.88-v.t)*6),0,1) : (v.orb ? (0.66 + 0.27*v.u) * Math.clamp(Math.min((v.t-0.22)*2.6, (1.12-v.t)*10),0,1) : (0.42 + 0.38*v.particle_random_3) * Math.clamp(Math.min(v.particle_age*8, (1-v.p)*2),0,1));"
    "v.tile = v.seal ? 0 : (v.orb ? 1 : (v.p > 0 ? (v.p < 0.18 ? 4 : (v.p < 0.65 ? 3 : 5)) : 2));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rune_bolt",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/rune_bolt"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.78},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 48},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.7 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.x * Math.cos(v.a) - v.z * Math.sin(v.a)", "v.y", "v.x * Math.sin(v.a) + v.z * Math.cos(v.a)"],
                "rotation": "v.seal ? v.sign * 90 * v.t : v.ray",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.seal ? v.sign*Math.cos(v.a) : (v.orb ? v.sign*Math.cos(v.a + 45*v.i - 90) : Math.cos(v.ray))", "v.seal ? 0.19*v.sign : (v.orb ? v.sign*0.38 : 0.55)", "v.seal ? v.sign*Math.sin(v.a) : (v.orb ? v.sign*Math.sin(v.a + 45*v.i - 90) : Math.sin(v.ray))"],
                },
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 6,
                    "uv": [0, "32 * v.tile"], "uv_size": [SIDE, SIDE],
                },
            },
        },
    },
}
