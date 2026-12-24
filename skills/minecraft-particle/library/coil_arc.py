"""Two snaps across a one-block gap. Bind halfway between terminals on the local X axis."""
from PIL import Image
from meridian import Cast, gate
from pixels import rgb

TAGS = ["glow", "burst"]
TECHNIQUE = "coil"
PREVIEW = dict(every=1.5, width=2.0, height=1.45, floor=.55, body=False)
SECONDS = 3
PATHS = [
    "44554433344454444", "44555665433323444", "44434555543223444",
    "44334455544433444", "44444444444444444", "44444444444444444",
    "44433345444433444", "44332212345566544", "44433223445555444",
    "44443344455444444", "44444444444444444",
]


def draw(t,w,h):
    im=Image.new("RGBA",(w,h))
    for x,s in enumerate(PATHS[t]):
        y=int(s)
        if t in (0,6) and 3 < x < 13 or t in (4,5,10) and 0 < x < 16:
            continue
        if t in (1,2,7,8):
            im.putpixel((x,y+1),rgb("8750ed"))
            if x%4!=2:
                im.putpixel((x,y-1),rgb("6daeff"))
        im.putpixel((x,y),rgb("f7ffff" if t in (1,2,7,8) else "9c93ff"))
    for x in (1,15):
        if t in (0,1,6,7):
            for y in (2,3,5,6):
                im.putpixel((x,y),rgb("c8edff" if y in (3,5) else "9978ef"))
    return im


cast=Cast("coil_arc",.76)
cast.add(draw,17/32,gate(.1,.65,.01,.01),height=9/32,y=0,anim="(v.time-.1)*20",frames=11)

# Append a synchronized, six-block strip. Leave the original terminal animation
# in the top bank for command and locator use without Script API variables.
STRIP = 96
TOP = cast.texture().height


def texture():
    original = cast.texture()
    result = Image.new("RGBA", (original.width, TOP + 2 * 11 * len(PATHS)))
    result.paste(original)
    for index in range(len(PATHS)):
        tile = draw(index, 17, 9).crop((0, 0, 16, 9))
        for x in range(0, STRIP, 16):
            result.paste(tile, (x, TOP + index * 11 + 1))
            result.paste(tile.transpose(Image.Transpose.FLIP_LEFT_RIGHT),
                         (x, TOP + (index + len(PATHS)) * 11 + 1))
    return result


PARTICLE = cast.file()
parts = PARTICLE["particle_effect"]["components"]
parts["minecraft:emitter_local_space"] = {"position": True, "rotation": True}
parts["minecraft:emitter_rate_steady"]["max_particles"] = "(v.live??0)?1:7"
parts["minecraft:particle_lifetime_expression"]["max_lifetime"] = "((v.live??0)?0.13:0.76)-v.emitter_age"
parts["minecraft:particle_motion_parametric"]["rotation"] = "(v.face??0)*(v.slope??0)"
face = parts["minecraft:particle_appearance_billboard"]
face["size"][0] = "(v.live??0)?v.segment/2:v.w"
face["direction"]["custom_direction"] = ["(v.live??0)?v.sx:v.nx", 0, "(v.live??0)?v.sz:v.nz"]
uv = face["uv"]
uv["texture_height"] = TOP + 22 * len(PATHS)
uv["uv_size"][0] = "(v.live??0)?16*v.segment:v.tw"
uv["uv"][0] = f"(v.live??0)?(v.face<0?{STRIP}-16*v.segment:0):({uv['uv'][0]})"
uv["uv"][1] = (f"(v.live??0)?{TOP+1}+11*((v.face<0?11:0)+"
               f"Math.min(10,Math.floor((v.clock+v.particle_age)*20))):({uv['uv'][1]})")
