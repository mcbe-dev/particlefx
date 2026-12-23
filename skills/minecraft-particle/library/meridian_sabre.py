"""Meridian sabre. A jade sweep with a brass inner edge."""
from meridian import Cast, beat, gate

TAGS = ['trail', 'burst', 'magic']
PREVIEW = {'every': 1.23, 'width': 4.35, 'height': 2.9, 'floor': 0, 'body': True, 'front': 0}
SECONDS = 2.46

cast = Cast("meridian_sabre", 1.07, "v.u=Math.clamp((v.time-.34)*1.8,0,1);")
cast.add("sabre",1.625,gate(.1,.69,.01,.01),y="1.54-.23*v.time",
         angle=-46,roll=-46,tilt=3.125,
         anim="(v.time-.1)*28",frames=16)

texture = cast.texture
PARTICLE = cast.file()
