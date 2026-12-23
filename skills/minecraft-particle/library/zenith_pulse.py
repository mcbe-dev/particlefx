"""Four rapid impacts from the caster's feet to the rim of the sundial."""
from meridian import Cast, gate

TAGS = ['burst', 'magic', 'glow']
PREVIEW = {'every': 2.35, 'width': 7.6, 'height': 4.85, 'floor': 0, 'body': True, 'front': 0}
SECONDS = 4.7

hold = .3
cast = Cast("zenith_pulse", 2.26, slots_per_second=50)
cast.add("dial",3,gate(0,2.17,.58,.29),flat=True,roll="150*v.time")

# Strike every three ticks. Offset adjacent rings and leave the outer flash
# on screen longer. Its projected outer edge meets the brass band.
for start, radius, count, offset, duration in (
    (.80, .23, 3, 0, .35),
    (.95, .92, 5, 36, .35),
    (1.10, 1.61, 8, 0, .35),
    (1.25, 2.29, 12, 15, .50),
):
    angle = f"({360/count}*v.j+{offset})"
    # Keep the original attack and final flecks. Extend the rolling clouds.
    age = f"(v.time-{start})"
    mid = f"Math.clamp(({age}-4*{duration}/12)/({duration}/2+{hold}),0,1)"
    anim = f"({age}-{hold}*{mid})*12/{duration}"
    cast.add("blast",.69,gate(start,round(start+duration+hold,2),.01,.01),
             count=count, tilt=1.65, angle=angle,
             x=f"-{radius}*Math.sin({angle})", z=f"{radius}*Math.cos({angle})",
             y=.39, roll="90*Math.mod(v.j,4)", anim=anim, frames=12)

texture = cast.texture
PARTICLE = cast.file()
