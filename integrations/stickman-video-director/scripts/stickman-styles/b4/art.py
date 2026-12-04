import sys; sys.path.insert(0,'/workspace/anim-kits/stickman-styles-work/common')
from art import *
from PIL import ImageDraw
def scene(after):
    im=canvas(1280,720,(18,24,34,255)); d=ImageDraw.Draw(im)
    d.rectangle((0,590*S,1280*S,720*S),fill=(34,40,52,255))
    d.rectangle((760*S,150*S,1180*S,590*S),fill=(54,64,78,255))  # wall/shelf
    # jug
    d.rectangle((860*S,330*S,980*S,540*S),outline=(200,210,220,255),width=5*S)
    lvl=500 if after else 380
    d.rectangle((864*S,lvl*S,976*S,536*S),fill=(70,140,210,255))
    d.rectangle((900*S,300*S,940*S,332*S),outline=(200,210,220,255),width=5*S)
    stick(d,1090,500,1.5,color=(235,232,222),body=(235,232,222),arm='up' if after else 'down',mouth='o' if after else 'flat',seed=4)
    return fin(im)
scene(False).save('b4/art/before.png'); scene(True).save('b4/art/after.png')
