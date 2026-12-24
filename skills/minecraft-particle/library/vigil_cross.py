"""Cantor cross. Two eight-block staves ignite along perpendicular axes at tick 24."""
from meridian import Cast, beat, gate

TAGS = ['burst', 'trail', 'magic']
TECHNIQUE = "cross"
PREVIEW = {'every': 2.21, 'width': 9.6, 'height': 6.5, 'floor': 0, 'body': False, 'front': 0}
SECONDS = 4.42

cast = Cast("vigil_cross", 2.05, "v.a=90*v.j;")
cast.add("score",4,gate(0,1.45,.49,.15),release_at=1.2,radial=True,flat=True,height=1.14,count=2,roll="v.a",y=".024+.01*v.j")
cast.add("bolt",4,gate(1.145,1.546,.055,.15),release_at=1.2,radial=True,count=2,y=.47,angle="v.a",height=1.29,frames=3,anim="Math.mod(v.time*16,3)")
cast.add("star",.89,beat(1.2,.68),count=4,y=.71,x="3.84*Math.sin(v.a)",z="3.84*Math.cos(v.a)",angle="v.a+42")
cast.add("flare",1.61,beat(1.2,.69),y=1.69,frames=3,anim="Math.mod(v.time*13,3)")

texture = cast.texture
PARTICLE = cast.ranged_file(8, {"star"}, centered=True)
