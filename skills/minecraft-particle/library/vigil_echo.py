"""One sustained rotating fire plume that burns away from its base."""
from meridian import Cast, gate, ramp

TAGS = ['burst', 'magic', 'glow']
PREVIEW = {'every': 2.95, 'width': 4.4, 'height': 4.55, 'floor': 0, 'body': False, 'front': 0}
SECONDS = 5.9

cast = Cast("vigil_echo", 2.83,
            "v.age=v.time-1.72-.036*v.j;"
            "v.turn=65*v.time;v.a=v.j*137+v.turn;v.r=.22+.18*Math.mod(v.j,5)+.26*v.age;")
cast.add("seal",1.65,gate(0,2.25,.32,.52),flat=True,roll="-v.turn")
cast.add("flame",1.55,ramp(.55,.25),y=1.59,angle="90*v.j+v.turn",count=2,
         frames=19,anim="v.time<1.75?Math.mod(v.time*15,4):4+(v.time-1.75)*20")
cast.add("ember",.125,"v.age>0&&v.age<.5?1:0",count=14,
         x="-v.r*Math.sin(v.a)",z="v.r*Math.cos(v.a)",angle="v.a",
         y=".27+.151*v.j+v.age*1.82",frames=5,anim="v.age*10")

texture = cast.texture
PARTICLE = cast.file()
