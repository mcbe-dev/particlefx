"""Orange crumbs and torn greens scatter on each bite at the muzzle."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = dict(every=0.5, width=1.4, height=1.01, floor=0.61, front=0, body=False)
SECONDS = 1.5
PALETTE = {'a': 'ffdf80', 'b': 'ff9925', 'c': 'cc531d', 'd': 'bce866', 'e': '65ae3c', 'f': '326640'}
FRAMES = [
    '.../.a./.b.',
    '.../.ab/.c.',
    '.../.b./.c.',
    '.../.b./...',
    '.../.d./.e.',
    '.../.de/.f.',
    '.../.de/.f.',
    '.../.e./...',
]


def texture():
    # One empty row above and below each frame keeps atlas neighbours out.
    return strip([sprite([""] + frame.split("/"), PALETTE) for frame in FRAMES], 3, 5)


UPDATE = (
    'v.u=Math.clamp(v.particle_age/v.particle_lifetime,0,1);'
    'v.a=v.yaw??0;'
    'v.x=(.04+.36*v.u)*(2*v.particle_random_1-1);v.y=v.u*(.17+.31*v.particle_random_2)-.83*v.u*v.u;v.z=.04+(.06+.23*v.particle_random_3)*v.u;'
    'v.tile=(v.particle_random_4<.27?4:0)+Math.min(3,Math.floor(v.u*4));'
)

COMPONENTS = {
    "minecraft:emitter_lifetime_once": {
        "active_time": 0.05
    },
    "minecraft:emitter_shape_point": {},
    "minecraft:emitter_rate_instant": {
        "num_particles": 5
    },
    "minecraft:particle_lifetime_expression": {
        "max_lifetime": 0.39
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
        "rotation": "(v.particle_random_1-.5)*(140+420*v.u)"
    },
    "minecraft:particle_appearance_billboard": {
        "size": [
            0.09375,
            0.09375
        ],
        "facing_camera_mode": "lookat_xyz",
        "uv": {
            "texture_width": 3,
            "texture_height": 40,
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
    "description": {"identifier": "mcfx:carrot_crunch", "basic_render_parameters": {
        "material": "particles_alpha", "texture": "textures/particle/mcfx/carrot_crunch"}},
    "components": COMPONENTS,
}}
