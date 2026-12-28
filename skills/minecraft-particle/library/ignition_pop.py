"""Short ignition flash and soot. Bind to the exhaust for a single launch."""
from pixels import sprite, strip

TAGS = ['burst', 'glow', 'cloud']
PREVIEW = dict(every=0.85, width=2.25, height=1.62, floor=0.5, focus_z=-0.4, body=False)
SECONDS = 2.55
PALETTE = {'a': 'fffbd1', 'b': 'ffd34c', 'c': 'ff8928', 'd': 'da4220', 'e': '8a3430', 'f': '61535a', 'g': '93838a'}
FRAMES = [
    '..bb../.baab./baaaab/.baab./..bb../......',
    '..cc../.cbbc./cbaabc/cbaabc/.cbbc./..dc..',
    '..c.d./.dbbc./cbbbcd/dcbcc./.cc.d./..d...',
    '...d../.cc.d./dc..cd/.d.dd./..de../......',
    '..gg../.gffg./gf..ff/.f..f./..ff../......',
    '..g.../....g./.f...f/....f./..f.../......',
    '....../.f..../....../....f./....../......',
]


def texture():
    # One empty row above and below each frame keeps atlas neighbours out.
    return strip([sprite([""] + frame.split("/"), PALETTE) for frame in FRAMES], 6, 8)


UPDATE = (
    'v.u=Math.clamp(v.particle_age/v.particle_lifetime,0,1);'
    'v.a=v.yaw??0;'
    'v.r=.20*v.u*v.particle_random_2;v.theta=360*v.particle_random_1;'
    'v.x=v.r*Math.sin(v.theta);v.y=v.r*Math.cos(v.theta)+.16*v.u*v.u;v.z=-(.77+.43*v.particle_random_3)*v.u;'
    'v.tile=Math.min(6,Math.floor(7*v.u));'
)

COMPONENTS = {
    "minecraft:emitter_lifetime_once": {
        "active_time": 0.16
    },
    "minecraft:emitter_shape_point": {},
    "minecraft:emitter_local_space": {
        "position": True,
        "rotation": True
    },
    "minecraft:emitter_rate_steady": {
        "spawn_rate": 40,
        "max_particles": 17
    },
    "minecraft:particle_lifetime_expression": {
        "max_lifetime": 0.38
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
        "rotation": "v.theta"
    },
    "minecraft:particle_appearance_billboard": {
        "size": [
            0.1875,
            0.1875
        ],
        "facing_camera_mode": "lookat_xyz",
        "uv": {
            "texture_width": 6,
            "texture_height": 56,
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
    "description": {"identifier": "mcfx:ignition_pop", "basic_render_parameters": {
        "material": "particles_alpha", "texture": "textures/particle/mcfx/ignition_pop"}},
    "components": COMPONENTS,
}}
