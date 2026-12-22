"""Simple speed: cyan chevrons that race around the legs."""
from status import PREVIEW, SECONDS, bloom, orbit, paint, simple

FRAMES = bloom("""
cc.ww...
.cc.ww..
..cc.ww.
.cc.ww..
cc.ww...
""")


def texture():
    both = [[row + row[::-1] for row in frame] for frame in FRAMES]
    return paint(both, {"w": "d8ffff", "c": "4ce4f4"})


MOTION = orbit(0.65, -420, low=0.15, high=0.9)
# Each arrow is visible from one side. Sample both orientations at twice the original rate.
PARTICLE = simple("simple_speed", FRAMES, MOTION, lifetime="Math.random(0.6, 0.9)", rate=18)
BILLBOARD = PARTICLE["particle_effect"]["components"]["minecraft:particle_appearance_billboard"]
X, _, Z = MOTION["minecraft:particle_motion_parametric"]["relative_position"]
BACK = "variable.particle_random_4 < 0.5"
SIDE = f"({BACK} ? -1 : 1)"
# The local right axis is parallel to (z, 0, -x). Mirror the inward-facing sprite
# to cancel its reversed axis. A slight upward tilt keeps both readable from above.
BILLBOARD.update({
    "facing_camera_mode": "direction_z",
    "direction": {"mode": "custom", "custom_direction": [f"{SIDE} * {X}", 0.28, f"{SIDE} * {Z}"]},
})
WIDTH = len(FRAMES[0][0])
BILLBOARD["uv"]["texture_width"] = 2 * WIDTH
BILLBOARD["uv"]["flipbook"]["base_UV"] = [f"{BACK} ? {WIDTH} : 0", 0]
