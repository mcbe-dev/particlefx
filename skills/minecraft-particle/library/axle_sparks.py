"""Short fan of incandescent filings. Emit at a scraping axle with travel yaw."""
from pixels import sprite, strip

TAGS = ['burst', 'glow', 'trail']
PREVIEW = dict(every=0.55, width=2.3, height=1.66, floor=0.02, focus_z=-0.55, body=False)
SECONDS = 1.65
PALETTE = {'a': 'fffed4', 'b': 'ffd04d', 'c': 'ff8b2a', 'd': 'c64423'}
FRAMES = [
    '.../.a./...',
    '.b./bab/.b.',
    '.../.a./.b.',
    '.../.b./...',
    '.../.c./...',
    '.../.d./...',
]


def texture():
    # One empty row above and below each frame keeps atlas neighbours out.
    return strip([sprite([""] + frame.split("/"), PALETTE) for frame in FRAMES], 3, 5)


UPDATE = (
    'v.u=Math.clamp(v.particle_age/v.particle_lifetime,0,1);'
    'v.a=v.yaw??0;'
    'v.h=.22+.39*v.particle_random_2;'
    'v.x=(v.particle_random_1-.5)*v.u*1.05;v.y=.04+v.h*Math.abs(Math.sin(235*v.u))*(1-.84*v.u);v.z=-(.55+.91*v.particle_random_3)*v.u;'
    'v.tile=Math.min(5,Math.floor(6*v.u));'
)

COMPONENTS = {
    "minecraft:emitter_lifetime_once": {
        "active_time": 0.05
    },
    "minecraft:emitter_shape_point": {},
    "minecraft:emitter_rate_instant": {
        "num_particles": 10
    },
    "minecraft:particle_lifetime_expression": {
        "max_lifetime": 0.41
    },
    "minecraft:particle_initialization": {
        "per_update_expression": UPDATE
    },
    "minecraft:particle_motion_parametric": {
        "relative_position": [
            "v.x*Math.cos(v.a)-v.z*Math.sin(v.a)",
            "v.y",
            "v.x*Math.sin(v.a)+v.z*Math.cos(v.a)"
        ],
        "rotation": "40*Math.sin(360*v.particle_random_4)"
    },
    "minecraft:particle_appearance_billboard": {
        "size": [
            0.09375,
            0.09375
        ],
        "facing_camera_mode": "lookat_xyz",
        "uv": {
            "texture_width": 3,
            "texture_height": 30,
            "uv": [
                0,
                "1+5*v.tile"
            ],
            "uv_size": [
                3,
                3
            ]
        }
    }
}
PARTICLE = {"format_version": "1.10.0", "particle_effect": {
    "description": {"identifier": "mcfx:axle_sparks", "basic_render_parameters": {
        "material": "particles_alpha", "texture": "textures/particle/mcfx/axle_sparks"}},
    "components": COMPONENTS,
}}
