"""Levitation: three pale, double-sided halos rising from the feet past the head."""
import math

from pixels import rgb, strip
from status import PREVIEW, SECONDS

TAGS = ["magic", "orbit"]
SIDE = 28
FRAMES = 16
PALETTE = [rgb(c) for c in ("ffffff", "ceffff", "a8c8f0", "8a7fd0")]


def texture():
    # Flip U on the reverse face. A transparent gutter separates each tile.
    tiles = []
    for tick in range(FRAMES):
        tile = {}
        for i in range(2,SIDE-2):
            for j in range(2,SIDE-2):
                x,z = i-13.5,j-13.5
                r = math.hypot(x,z)
                if not 9.5 <= r < 11.5:
                    continue
                a = math.atan2(z,x)
                step = (round(12*a/math.pi)+24)%24
                if tick < 3 and step%6 > 2*tick+1:
                    continue
                if tick >= 12 and (step*7+i//2+j//2)%8 < (tick-11)*2:
                    continue
                shade = 0 if x+z < -6 else 1 if x+z < 3 else 2
                if r<10.4 or step%6==0:
                    shade += 1
                for back in (0,1):
                    u = SIDE-1-i if back else i
                    tile[u+back*SIDE,j] = PALETTE[shade]
                    tile[u+(back+2)*SIDE,j] = PALETTE[min(3,shade+1)]
        tiles.append(tile)
    return strip(tiles,SIDE*4,SIDE)


# Two close parallel layers give each halo a blue lower lip. Pair opposite
# normals so a rising halo is visible even after it passes the observer.
UPDATE = (
    "v.birth=3.15-v.particle_lifetime;"
    "v.slot=Math.clamp(Math.floor(v.birth*8-.001),0,11);"
    "v.wave=Math.floor(v.slot/4);"
    "v.back=Math.mod(v.slot,2);v.sign=1-2*v.back;"
    "v.lower=Math.mod(Math.floor(v.slot/2),2);"
    "v.age=v.birth+v.particle_age-.51-.5*v.wave;"
    "v.turn=42*Math.sin(v.wave*120+v.age*100+15);"
    "v.tick=Math.clamp(Math.floor(v.age*10),0,15);"
)
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:effect_levitation_rings",
            "basic_render_parameters": {"material": "particles_alpha",
                "texture": "textures/particle/mcfx/effect_levitation_rings"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 1.5},
            "minecraft:emitter_rate_steady": {"spawn_rate": 16, "max_particles": 25},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.15-v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": [0,".16+1.24*v.age-.025*v.lower",0],
                "rotation": "v.sign*(v.turn+v.age*62+v.wave*120)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": [0.875,0.875],
                "facing_camera_mode": "direction_z",
                "direction": {"mode": "custom", "custom_direction": [
                    "v.sign*.29*Math.sin(v.turn)", "v.sign", "v.sign*.29*Math.cos(v.turn)"]},
                "uv": {"texture_width": SIDE*4, "texture_height": SIDE*FRAMES,
                       "uv": [f"{SIDE}*(v.back+2*v.lower)",f"{SIDE}*(v.age<0?15:v.tick)"],
                       "uv_size": [SIDE,SIDE]},
            },
        },
    },
}
