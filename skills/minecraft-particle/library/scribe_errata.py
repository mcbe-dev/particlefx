"""Archive Scribe. Four pages snap shut."""
from meridian import Cast, beat, gate

TAGS = ['magic', 'orbit', 'structure']
PREVIEW = {'every': 2.64, 'width': 4.55, 'height': 4.5, 'floor': 0, 'body': True, 'front': 0}
SECONDS = 5.28

cast = Cast("scribe_errata", 2.48, "v.q=Math.clamp((v.time-1.34)*2.7,0,1);v.a=v.j*90+172*v.time;v.r=1.45-v.q*.81;")
cast.add("rose",1.76,gate(.02,2.28,.54,.37),flat=True,roll="-42*v.time")
cast.add("page",.67,gate(.63,2.25,.54,.37),count=4,x="-v.r*Math.sin(v.a)",
         z="v.r*Math.cos(v.a)",y="1.05+.23*Math.sin(v.a*2)",angle="v.a",roll="21*(1-v.q)")
cast.add("seal_flash",.58,beat(1.69,.55),y=1.25,z=.98)

texture = cast.texture
PARTICLE = cast.file()
