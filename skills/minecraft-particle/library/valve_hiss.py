"""Brief upward pressure release from a piston vent. Trigger once on opening."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = dict(every=1.25, width=2.3, height=1.66, floor=0.2, front=0, body=False)
SECONDS = 3.75
PALETTE = {'a': 'f4ffff', 'b': 'd2e7ec', 'c': 'a0b8c6', 'd': '718799'}
FRAMES = [
    '......./......./...a.../..aba../...b.../......./.......',
    '......./..aa.../.aaab../.ababb./..bbc../...c.../.......',
    '..aaa../.aaabb./.ab..bb/ab...bc/.bb..cc/..bcc../...c...',
    '.aaa.../ab..bb./b....bb/b.....c/.b...cc/.bcc.c./...c...',
    '.aa..b./a.....b/b....../......c/.....c./..bc.../.......',
    '..b..../......b/......./......./....c../.c...../.......',
]


def texture():
    # One empty row above and below each frame keeps atlas neighbours out.
    return strip([sprite([""] + frame.split("/"), PALETTE) for frame in FRAMES], 7, 9)


UPDATE = (
    'v.u=Math.clamp(v.particle_age/v.particle_lifetime,0,1);'
    'v.a=v.yaw??0;'
    'v.theta=360*v.particle_random_1;v.r=.22*v.u*v.u*v.particle_random_2;'
    'v.x=v.r*Math.cos(v.theta);v.y=(.93+.24*v.particle_random_3)*v.u*(1.5-.5*v.u);v.z=v.r*Math.sin(v.theta);'
    'v.tile=Math.min(5,Math.floor(6*v.u));'
)

COMPONENTS = {
    "minecraft:emitter_lifetime_once": {
        "active_time": 0.36
    },
    "minecraft:emitter_shape_point": {},
    "minecraft:emitter_rate_steady": {
        "spawn_rate": 22,
        "max_particles": 15
    },
    "minecraft:particle_lifetime_expression": {
        "max_lifetime": 0.62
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
        "rotation": "35*v.u*Math.sin(v.theta)"
    },
    "minecraft:particle_appearance_billboard": {
        "size": [
            0.21875,
            0.21875
        ],
        "facing_camera_mode": "lookat_xyz",
        "uv": {
            "texture_width": 7,
            "texture_height": 54,
            "uv": [
                0,
                "1+9*v.tile"
            ],
            "uv_size": [
                7,
                7
            ]
        }
    }
}
PARTICLE = {"format_version": "1.10.0", "particle_effect": {
    "description": {"identifier": "mcfx:valve_hiss", "basic_render_parameters": {
        "material": "particles_alpha", "texture": "textures/particle/mcfx/valve_hiss"}},
    "components": COMPONENTS,
}}
