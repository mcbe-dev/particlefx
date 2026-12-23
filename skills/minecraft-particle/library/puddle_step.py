"""A small crown of water droplets. Trigger once where a foot meets water."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = dict(every=0.42, width=1.85, height=1.33, floor=0.02, front=0, body=False)
SECONDS = 1.26
PALETTE = {'a': 'edffff', 'b': '97eafa', 'c': '41addb', 'd': '2573b8'}
FRAMES = [
    '.../.b./.c./...',
    '.a./.b./.c./.d.',
    '.a./.bc/.c./...',
    '.../ab./bc./...',
    '.../.b./.c./...',
    '.../.c./.../...',
]


def texture():
    # One empty row above and below each frame keeps atlas neighbours out.
    return strip([sprite([""] + frame.split("/"), PALETTE) for frame in FRAMES], 3, 6)


UPDATE = (
    'v.u=Math.clamp(v.particle_age/v.particle_lifetime,0,1);'
    'v.a=v.yaw??0;'
    'v.theta=360*v.particle_random_1;v.r=.08+(.21+.38*v.particle_random_3)*v.u;'
    'v.x=v.r*Math.sin(v.theta);v.y=.06+v.u*(1-v.u)*(1+1.12*v.particle_random_2);v.z=v.r*Math.cos(v.theta);'
    'v.tile=Math.min(5,Math.floor(6*v.u));'
)

COMPONENTS = {
    "minecraft:emitter_lifetime_once": {
        "active_time": 0.05
    },
    "minecraft:emitter_shape_point": {},
    "minecraft:emitter_rate_instant": {
        "num_particles": 9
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
        "rotation": "12*Math.sin(v.theta)*(2*v.u-1)"
    },
    "minecraft:particle_appearance_billboard": {
        "size": [
            0.09375,
            0.125
        ],
        "facing_camera_mode": "lookat_xyz",
        "uv": {
            "texture_width": 3,
            "texture_height": 36,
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
    "description": {"identifier": "mcfx:puddle_step", "basic_render_parameters": {
        "material": "particles_alpha", "texture": "textures/particle/mcfx/puddle_step"}},
    "components": COMPONENTS,
}}
