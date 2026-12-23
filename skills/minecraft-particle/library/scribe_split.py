"""Dawn Split. A gilded teal edge scatters ivory pages."""
from meridian import Cast, beat, gate

TAGS = ['trail', 'magic', 'burst']
PREVIEW = {'every': 1.46, 'width': 4.35, 'height': 3.0, 'floor': 0, 'body': True, 'front': 0}
SECONDS = 2.92

cast = Cast("scribe_split", 1.3, "v.u=Math.clamp((v.time-.34)*1.8,0,1);")
cast.add("ink",1.625,gate(.1,.69,.01,.01),y="1.54-.23*v.time",
         angle=-62,roll=-62,tilt=1.65,
         anim="(v.time-.1)*28",frames=16)
cast.add("page",.19,beat(.36,.69),count=4,x="(v.j-1.5)*(.18+v.u*.58)",y="1.01+.14*v.j+.51*v.u-.91*v.u*v.u",z="1.35+.54*v.u",roll="(v.j-1.5)*231*v.u")

texture = cast.texture
PARTICLE = cast.file()
