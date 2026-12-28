"""Sustained cool jet. Bind to a rear nozzle along local -Z, renew every 0.8 s."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = dict(every=1.2, width=2.45, height=1.76, floor=0.53, focus_z=-0.63, body=False)
SECONDS = 3.6
PALETTE = {'a': 'f5ffff', 'b': '98fbff', 'c': '23dae9', 'd': '2189ff', 'e': '3752c9', 'f': '573794'}
FRAMES = [
    '..bb../.baab./baaaab/baaaab/.baab./..bb..',
    '..cc../.baab./caaaab/baaaac/.baab./..cc..',
    '..cc../.cbbc./.baab./cbaabc/.cbbc./...c..',
    '....../..cc../.cbbc./.cbbc./..cc../......',
    '....../..dd../.dccd./.dccd./..dd../......',
    '....../...d../..cd../..dc../..d.../......',
    '....../....../..de../..ed../....../......',
    '....../....../...e../....../....../......',
]


def texture():
    # One empty row above and below each frame keeps atlas neighbours out.
    return strip([sprite([""] + frame.split("/"), PALETTE) for frame in FRAMES], 6, 8)


UPDATE = (
    'v.u=Math.clamp(v.particle_age/v.particle_lifetime,0,1);'
    'v.a=v.yaw??0;'
    'v.theta=360*v.particle_random_1;v.r=(.028+.085*v.u)*v.particle_random_2;'
    'v.x=v.r*Math.cos(v.theta);v.y=v.r*Math.sin(v.theta);v.z=-(1.28+.22*v.particle_random_3)*v.u;'
    'v.tile=Math.min(7,Math.floor(8*v.u));'
)

COMPONENTS = {
    "minecraft:emitter_lifetime_once": {
        "active_time": 0.8
    },
    "minecraft:emitter_shape_point": {},
    "minecraft:emitter_local_space": {
        "position": True,
        "rotation": True
    },
    "minecraft:emitter_rate_steady": {
        "spawn_rate": 58,
        "max_particles": 18
    },
    "minecraft:particle_lifetime_expression": {
        "max_lifetime": 0.29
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
        "rotation": "0"
    },
    "minecraft:particle_appearance_billboard": {
        "size": [
            0.1875,
            0.1875
        ],
        "facing_camera_mode": "lookat_xyz",
        "uv": {
            "texture_width": 6,
            "texture_height": 64,
            "uv": [
                0,
                "1+8*v.tile"
            ],
            "uv_size": [
                6,
                6
            ]
        }
    }
}
PARTICLE = {"format_version": "1.10.0", "particle_effect": {
    "description": {"identifier": "mcfx:nitro_jet", "basic_render_parameters": {
        "material": "particles_alpha", "texture": "textures/particle/mcfx/nitro_jet"}},
    "components": COMPONENTS,
}}
