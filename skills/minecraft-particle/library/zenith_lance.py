"""Keeper lance. A brass rangefinder charges a ten-block spirit beam at tick 22."""
from meridian import Cast, beat, gate

TAGS = ['trail', 'glow', 'magic']
TECHNIQUE = "lane"
PREVIEW = {'every': 2.01, 'width': 12.4, 'height': 5.2, 'floor': 0, 'body': False, 'focus_z': 5}
SECONDS = 4.02

cast = Cast("zenith_lance", 1.85, "v.q=Math.clamp((v.time-1.1)*2.2,0,1);")
cast.add("rail",5,gate(0,1.38,.45,.23),release_at=1.1,flat=True,z=5,height=.82,roll=90)
cast.add("lens",.87,gate(.08,1.54,.53,.32),y=1.14,z="(v.linked??0)?0.22:2.15",roll="210*v.time")
cast.add("bolt",5,gate(1.045,1.47,.055,.15),height=.96,z=5,y=1.14,release_at=1.1,angle=90,frames=3,anim="Math.mod(v.time*18,3)")
cast.add("bolt",5,gate(1.045,1.47,.055,.15),height=.81,z=5,y=1.14,release_at=1.1,flat=True,roll=90,frames=3,anim="Math.mod(v.time*18,3)")
cast.add("star",1.35,beat(1.12,.61),z=9.84,y=1.14,roll="70*v.q")
cast.add("spark",.24,beat(1.13,.57),count=5,z="1+v.j*1.75+v.q",y="1.14+v.q*(1+Math.mod(v.j,2))",roll=33)

texture = cast.texture
PARTICLE = cast.ranged_file(10, {"star", "spark"})
