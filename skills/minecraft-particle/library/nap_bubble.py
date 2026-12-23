"""A sleeping bubble inflates and pops. Bind to a resting creature’s snout."""
from pixels import sprite, strip

TAGS = ['icon', 'drift']
PREVIEW = dict(every=1.85, width=1.5, height=1.08, floor=0.62, front=0, body=False)
SECONDS = 5.55
PALETTE = {'a': 'ffffff', 'b': 'c0efff', 'c': '78c1e0', 'd': '477ba9'}
FRAMES = [
    '........./........./........./........./....b..../....c..../........./........./.........',
    '........./........./........./....b..../...a.c.../....d..../........./........./.........',
    '........./........./...bbc.../..ba..c../..b...c../..c..cd../...cdd.../........./.........',
    '........./...bbc.../..baa.c../.ba....c./.b.....c./.c....bd./..c..cd../...cdd.../.........',
    '...bbc.../..b...c../.ba....c./.a.....c./.b.....c./.c....bd./.c...ccd./..c..dd../...dd....',
    '....b..../..b...c../.a.....c./........./b.......c/........./.c.....d./...c.d.../....d....',
    '........./.b......./.......c./........./........./c......../........d/........./....c....',
]


def texture():
    # One empty row above and below each frame keeps atlas neighbours out.
    return strip([sprite([""] + frame.split("/"), PALETTE) for frame in FRAMES], 9, 11)


UPDATE = (
    'v.u=Math.clamp(v.particle_age/v.particle_lifetime,0,1);'
    'v.a=v.yaw??0;'
    'v.x=.035*Math.sin(360*v.u);v.y=.055+.18*Math.sin(104*v.u)+.06*v.u;v.z=.075+.14*v.u;'
    'v.tile=v.u<.84?Math.min(4,Math.floor(v.u*7)):Math.min(6,5+Math.floor((v.u-.84)*12.5));'
)

COMPONENTS = {
    "minecraft:emitter_lifetime_once": {
        "active_time": 0.05
    },
    "minecraft:emitter_shape_point": {},
    "minecraft:emitter_local_space": {
        "position": True,
        "rotation": True
    },
    "minecraft:emitter_rate_instant": {
        "num_particles": 1
    },
    "minecraft:particle_lifetime_expression": {
        "max_lifetime": 1.4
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
            0.28125,
            0.28125
        ],
        "facing_camera_mode": "lookat_xyz",
        "uv": {
            "texture_width": 9,
            "texture_height": 77,
            "uv": [
                0,
                "1+11*v.tile"
            ],
            "uv_size": [
                9,
                9
            ]
        }
    }
}
PARTICLE = {"format_version": "1.10.0", "particle_effect": {
    "description": {"identifier": "mcfx:nap_bubble", "basic_render_parameters": {
        "material": "particles_alpha", "texture": "textures/particle/mcfx/nap_bubble"}},
    "components": COMPONENTS,
}}
