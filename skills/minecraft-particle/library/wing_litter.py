"""Dry leaves tumble outward and settle under the first downstroke. Spawn at ground level."""
from pixels import sprite, strip

TAGS = ['drift', 'burst']
PREVIEW = dict(every=1.6, width=3.3, height=2.38, floor=0.02, front=0, body=False)
SECONDS = 4.8
PALETTE = {'a': 'ffdf78', 'b': 'd99736', 'c': '965124', 'd': 'c4d86a', 'e': '7b9b3b', 'f': '4c6829'}
FRAMES = [
    '..a./.ab./bc../....',
    '..../.abb/abc./c...',
    '..../..../.bb./....',
    '...a/..ab/.bc./.c..',
    '..d./.de./ef../....',
    '..../.dee/def./f...',
    '..../..../.ee./....',
    '...d/..de/.ef./.f..',
    '..../..../.c../....',
]


def texture():
    # One empty row above and below each frame keeps atlas neighbours out.
    return strip([sprite([""] + frame.split("/"), PALETTE) for frame in FRAMES], 4, 6)


UPDATE = (
    'v.u=Math.clamp(v.particle_age/v.particle_lifetime,0,1);'
    'v.a=v.yaw??0;'
    'v.theta=360*v.particle_random_1;v.r=.12+(.59+.77*v.particle_random_2)*(1-(1-v.u)*(1-v.u));v.lift=.32+.42*v.particle_random_3;'
    'v.x=v.r*Math.sin(v.theta);v.y=.065+v.lift*Math.abs(Math.sin(v.u*245))*Math.max(0,1-v.u*1.15);v.z=v.r*Math.cos(v.theta);'
    'v.tile=v.u>.91?8:(v.particle_random_4<.48?4:0)+Math.mod(Math.floor(9*v.u+4*v.particle_random_2),4);'
)

COMPONENTS = {
    "minecraft:emitter_lifetime_once": {
        "active_time": 0.05
    },
    "minecraft:emitter_shape_point": {},
    "minecraft:emitter_rate_instant": {
        "num_particles": 12
    },
    "minecraft:particle_lifetime_expression": {
        "max_lifetime": 0.96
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
        "rotation": "v.theta+350*v.u*(1-v.u*.5)"
    },
    "minecraft:particle_appearance_billboard": {
        "size": [
            0.125,
            0.125
        ],
        "facing_camera_mode": "lookat_xyz",
        "uv": {
            "texture_width": 4,
            "texture_height": 54,
            "uv": [
                0,
                "1+6*v.tile"
            ],
            "uv_size": [
                4,
                4
            ]
        }
    }
}
PARTICLE = {"format_version": "1.10.0", "particle_effect": {
    "description": {"identifier": "mcfx:wing_litter", "basic_render_parameters": {
        "material": "particles_alpha", "texture": "textures/particle/mcfx/wing_litter"}},
    "components": COMPONENTS,
}}
