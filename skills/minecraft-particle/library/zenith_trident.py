"""Keeper trident. Three gold vanes open into ten-block lanes at tick 24."""
from meridian import Cast, beat, gate

TAGS = ['trail', 'magic', 'glow']
TECHNIQUE = "lane"
PREVIEW = {'every': 2.16, 'width': 14.4, 'height': 5.2, 'floor': 0, 'body': False, 'focus_z': 4.8}
SECONDS = 4.32

cast = Cast("zenith_trident", 2, "v.a=(v.j-1)*28.0749;")
path = dict(count=3,x="-5*Math.sin(v.a)",z="5*Math.cos(v.a)")
cast.add("rail",5,gate(.03,1.45,.54,.18),release_at=1.2,flat=True,height=.62,roll="90-v.a",**path)
cast.add("fork",5,gate(1.145,1.57,.055,.15),y=1.05,height=1.02,release_at=1.2,angle="90+v.a",frames=3,anim="Math.mod(v.time*16,3)",**path)
cast.add("fork",5,gate(1.145,1.57,.055,.15),y=1.05,height=.67,release_at=1.2,flat=True,roll="90-v.a",frames=3,anim="Math.mod(v.time*16,3)",**path)
cast.add("star",.89,beat(1.22,.61),count=3,y=1.05,x="-9.89*Math.sin(v.a)",z="9.89*Math.cos(v.a)",roll="v.a")
cast.add("lens",1.1,gate(.82,1.74,.3,.31),y=1.05,z="(v.linked??0)?0.1:2.45",roll="-155*v.time")

texture = cast.texture
PARTICLE = cast.ranged_file(10, {"star", "spark"})
