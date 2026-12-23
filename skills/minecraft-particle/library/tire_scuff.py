"""One worn skid segment per tire contact. Stamp every 0.4 blocks with travel yaw."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = dict(every=2, width=1.5, height=1.08, floor=0, front=0, body=False)
SECONDS = 6
PALETTE = {'a': '10131a', 'b': '191c25', 'c': '242732', 'd': '393943'}
FRAMES = [
    'cbbac/babac/bab.b/baabb/caabc/.abab/cbbab/babac',
    'cabab/bacbc/.abba/babbc/cacb./baabb/bb.ab/cabac',
    '.bbbc/babb./.bcab/ba.bb/cabb./.babc/bbbab/.c.bc',
    '.b.bc/bb.b./.b..b/bccbb/.b.c./.c.cb/bb.b./.c.b.',
    '.c..c/b..b./.c.../c..b./...c./.c..b/b..c./...c.',
    '....c/...../.c.../...../...../....c/c..../.....',
]


def texture():
    # One empty row above and below each frame keeps atlas neighbours out.
    return strip([sprite([""] + frame.split("/"), PALETTE) for frame in FRAMES], 5, 10)


UPDATE = (
    'v.u=Math.clamp(v.particle_age/v.particle_lifetime,0,1);'
    'v.a=v.yaw??0;'
    'v.x=0;v.y=.014;v.z=0;'
    'v.tile=v.u<.62?Math.floor(v.particle_random_1*2):Math.min(5,2+Math.floor((v.u-.62)*10.5));'
)

COMPONENTS = {
    "minecraft:emitter_lifetime_once": {
        "active_time": 0.05
    },
    "minecraft:emitter_shape_point": {},
    "minecraft:emitter_rate_instant": {
        "num_particles": 1
    },
    "minecraft:particle_lifetime_expression": {
        "max_lifetime": 1.42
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
        "rotation": "-v.a"
    },
    "minecraft:particle_appearance_billboard": {
        "size": [
            0.15625,
            0.25
        ],
        "facing_camera_mode": "direction_z",
        "direction": {
            "mode": "custom",
            "custom_direction": [
                0,
                -1,
                0
            ]
        },
        "uv": {
            "texture_width": 5,
            "texture_height": 60,
            "uv": [
                0,
                "1+10*v.tile"
            ],
            "uv_size": [
                5,
                8
            ]
        }
    }
}
PARTICLE = {"format_version": "1.10.0", "particle_effect": {
    "description": {"identifier": "mcfx:tire_scuff", "basic_render_parameters": {
        "material": "particles_alpha", "texture": "textures/particle/mcfx/tire_scuff"}},
    "components": COMPONENTS,
}}
