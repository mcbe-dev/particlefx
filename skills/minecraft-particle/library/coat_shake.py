"""A quick spray from wet fur. Set yaw at the middle of the back."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = dict(every=1.5, width=3.2, height=2.3, floor=0.64, front=0, body=False)
SECONDS = 4.5
PALETTE = {'a': 'f6ffff', 'b': '9de6ff', 'c': '4eb3ed', 'd': '296fae'}
FRAMES = [
    '.../.a./.b./...',
    '.a./.ab/.bc/...',
    '.../ab./bc./.d.',
    '.../.bc/.c./...',
    '.../.b./.../...',
]


def texture():
    # One empty row above and below each frame keeps atlas neighbours out.
    return strip([sprite([""] + frame.split("/"), PALETTE) for frame in FRAMES], 3, 6)


UPDATE = (
    'v.u=Math.clamp(v.particle_age/v.particle_lifetime,0,1);'
    'v.a=v.yaw??0;'
    'v.side=v.particle_random_4<.5?-1:1;'
    'v.x=v.side*(.18+(.43+.72*v.particle_random_2)*v.u);v.y=.055+v.u*(.69+1.44*v.particle_random_3)-2.04*v.u*v.u;v.z=(.5+v.u*.56)*(v.particle_random_1-.5);'
    'v.tile=Math.min(4,Math.floor(5*v.u));'
)

COMPONENTS = {
    "minecraft:emitter_lifetime_once": {
        "active_time": 0.45
    },
    "minecraft:emitter_shape_point": {},
    "minecraft:emitter_rate_steady": {
        "spawn_rate": 48,
        "max_particles": 26
    },
    "minecraft:particle_lifetime_expression": {
        "max_lifetime": 0.52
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
        "rotation": "-v.side*(58-120*v.u)"
    },
    "minecraft:particle_appearance_billboard": {
        "size": [
            0.09375,
            0.125
        ],
        "facing_camera_mode": "lookat_xyz",
        "uv": {
            "texture_width": 3,
            "texture_height": 30,
            "uv": [
                0,
                "1+6*v.tile"
            ],
            "uv_size": [
                3,
                4
            ]
        }
    }
}
PARTICLE = {"format_version": "1.10.0", "particle_effect": {
    "description": {"identifier": "mcfx:coat_shake", "basic_render_parameters": {
        "material": "particles_alpha", "texture": "textures/particle/mcfx/coat_shake"}},
    "components": COMPONENTS,
}}
