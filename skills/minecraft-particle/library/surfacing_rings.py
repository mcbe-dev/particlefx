"""A double ripple where a snout or fin breaks the water. Trigger at the surface."""
import math
from pixels import rgb, strip

TAGS = ["trail", "drift"]
PREVIEW = dict(every=1.7, width=2.85, height=1.75, floor=0, body=False)
SECONDS = 3.4
EDGE, COUNT = 38, 22
WATER = [rgb(hexcode) for hexcode in ("e1fffa", "87dade", "488fb9")]


def ring(tick):
    frame = {}
    for x in range(EDGE):
        for y in range(EDGE):
            dx, dz = x-18.5, y-18.5
            distance = math.hypot(dx, dz)
            angle = math.degrees(math.atan2(dx, dz))
            for echo in (0, 1):
                u = (tick - 5*echo) / (18 - 2*echo)
                if not 0 <= u < 1:
                    continue
                r = 2 + (16 - 5*echo) * (1 - (1-u)**1.55)
                gap = (angle + 37*echo + 9*math.sin(5*dx)) % 64
                if abs(distance-r) < .68 and gap > 6 + 56*u**3:
                    color = 2 if u > .73 else int(gap < 43 or echo)
                    frame[x,y+1] = WATER[color]
    return frame


def texture():
    return strip([ring(t) for t in range(COUNT)], EDGE, EDGE+2)


PARTICLE = {"format_version":"1.10.0","particle_effect":{
    "description":{"identifier":"mcfx:surfacing_rings","basic_render_parameters":{
        "material":"particles_alpha","texture":"textures/particle/mcfx/surfacing_rings"}},
    "components":{
        "minecraft:emitter_lifetime_once":{"active_time":.05},
        "minecraft:emitter_rate_instant":{"num_particles":1},
        "minecraft:emitter_shape_point":{"offset":[0,.018,0]},
        "minecraft:particle_lifetime_expression":{"max_lifetime":1.1},
        "minecraft:particle_appearance_billboard":{
            "size":[EDGE/32,EDGE/32],"facing_camera_mode":"direction_z",
            "direction":{"mode":"custom","custom_direction":[0,-1,0]},
            "uv":{"texture_width":EDGE,"texture_height":COUNT*(EDGE+2),
                  "uv":[0,"1+40*Math.min(21,Math.floor(v.particle_age*20))"],"uv_size":[EDGE,EDGE]}}
    }}}
