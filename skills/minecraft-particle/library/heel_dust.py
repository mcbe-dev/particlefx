"""A small dry kick of dust. Trigger once per planted heel."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = dict(every=0.32, width=1.65, height=1.19, floor=0.02, front=0, body=False)
SECONDS = 0.96
PALETTE = {'a': 'f3dbaf', 'b': 'd5ae7a', 'c': 'a68058', 'd': '75543e'}
FRAMES = [
    '...../...../..a../.bcc./.dc..',
    '....../.aa.../abbba./.bcccd/..cdd.',
    '..aa../.abba./abbcc./.bc.cc/..c.d.',
    '.a..b./ab..b./.b...c/..c.../....d.',
    '....b./.b..../.....c/....../......',
    '....../....../...c../....../......',
]


def texture():
    # One empty row above and below each frame keeps atlas neighbours out.
    return strip([sprite([""] + frame.split("/"), PALETTE) for frame in FRAMES], 6, 7)


UPDATE = (
    'v.u=Math.clamp(v.particle_age/v.particle_lifetime,0,1);'
    'v.a=v.yaw??0;'
    'v.r=360*v.particle_random_1;'
    'v.x=(.06+.29*v.u)*Math.sin(v.r);v.y=.068+.18*v.u+.085*Math.sin(145*v.u)*v.particle_random_2;v.z=(.055+.18*v.u)*Math.cos(v.r)-.18*v.u;'
    'v.tile=Math.min(5,Math.floor(6*v.u));'
)

COMPONENTS = {
    "minecraft:emitter_lifetime_once": {
        "active_time": 0.05
    },
    "minecraft:emitter_shape_point": {},
    "minecraft:emitter_rate_instant": {
        "num_particles": 3
    },
    "minecraft:particle_lifetime_expression": {
        "max_lifetime": 0.43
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
        "rotation": "v.u*(v.particle_random_3-.5)*64"
    },
    "minecraft:particle_appearance_billboard": {
        "size": [
            0.1875,
            0.15625
        ],
        "facing_camera_mode": "lookat_xyz",
        "uv": {
            "texture_width": 6,
            "texture_height": 42,
            "uv": [
                0,
                "1+7*v.tile"
            ],
            "uv_size": [
                6,
                5
            ]
        }
    }
}
PARTICLE = {"format_version": "1.10.0", "particle_effect": {
    "description": {"identifier": "mcfx:heel_dust", "basic_render_parameters": {
        "material": "particles_alpha", "texture": "textures/particle/mcfx/heel_dust"}},
    "components": COMPONENTS,
}}
