"""Three amber ticks pop above the ears when an animal notices a sound."""
from pixels import sprite, strip

TAGS = ['icon', 'burst']
PREVIEW = dict(every=1.5, width=1.72, height=1.24, floor=0.52, front=0, body=False)
SECONDS = 4.5
PALETTE = {'a': 'fff6af', 'b': 'ffc342', 'c': 'bd6321'}
FRAMES = [
    '............../............../............../............../............../......bc....../............../..............',
    '............../............../............../......ab....../......bc....../..cb..bc.bc.../..cb.....bc.../..............',
    '............../.....bab....../.....bab....../.ba...ab..ab../.ba...bc..ab../..cb..bc.bc.../..cb.....bc.../..............',
    '............../.....bab....../.....bab....../.ba...ab..ab../.ba...bc..ab../..cb..bc.bc.../..cb.....bc.../..............',
    '............../.....bab....../.....bab....../.ba...ab..ab../.ba...bc..ab../..cb..bc.bc.../..cb.....bc.../..............',
    '............../.....bab....../.....bab....../.ba...ab..ab../.ba...bc..ab../..cb..bc.bc.../..cb.....bc.../..............',
    '............../.....bab....../.....bab....../.ba...ab..ab../.ba.......ab../............../............../..............',
    '............../.....bab....../............../............../............../............../............../..............',
]


def texture():
    # One empty row above and below each frame keeps atlas neighbours out.
    return strip([sprite([""] + frame.split("/"), PALETTE) for frame in FRAMES], 14, 10)


UPDATE = (
    'v.u=Math.clamp(v.particle_age/v.particle_lifetime,0,1);'
    'v.a=v.yaw??0;'
    'v.x=0;v.y=.22+.095*Math.sin(v.u*135);v.z=0;'
    'v.tile=Math.min(7,Math.floor(v.u*8));'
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
        "max_lifetime": 0.44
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
            0.4375,
            0.25
        ],
        "facing_camera_mode": "lookat_xyz",
        "uv": {
            "texture_width": 14,
            "texture_height": 80,
            "uv": [
                0,
                "1+10*v.tile"
            ],
            "uv_size": [
                14,
                8
            ]
        }
    }
}
PARTICLE = {"format_version": "1.10.0", "particle_effect": {
    "description": {"identifier": "mcfx:ear_prick", "basic_render_parameters": {
        "material": "particles_alpha", "texture": "textures/particle/mcfx/ear_prick"}},
    "components": COMPONENTS,
}}
