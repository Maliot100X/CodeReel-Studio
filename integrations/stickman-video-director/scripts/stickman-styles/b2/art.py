import sys; sys.path.insert(0,'/workspace/anim-kits/stickman-styles-work/common')
from art import *
from PIL import ImageDraw
# background room (colored, warm)
im=canvas(1280,720,(246,232,205,255)); d=ImageDraw.Draw(im)
d.rectangle((0,560*S,1280*S,720*S),fill=(205,160,120,255))
d.rectangle((120*S,90*S,420*S,400*S),fill=(30,48,92,255)); d.rectangle((120*S,90*S,420*S,400*S),outline=(80,60,40,255),width=8*S)
d.line((270*S,90*S,270*S,400*S),fill=(80,60,40,255),width=6*S); d.line((120*S,245*S,420*S,245*S),fill=(80,60,40,255),width=6*S)
for (x,y) in [(170,140),(340,180),(210,330),(380,320)]: circ(d,(x,y),3,fill=(255,255,230,255))
circ(d,(1000,330),90,fill=(238,150,100,255),outline=(120,70,50,255),width=4)  # lamp shade
d.rectangle((995*S,420*S,1005*S,560*S),fill=(120,70,50,255))
# table
d.rectangle((560*S,470*S,900*S,490*S),fill=(150,100,70,255)); d.rectangle((590*S,490*S,610*S,620*S),fill=(120,80,55,255)); d.rectangle((850*S,490*S,870*S,620*S),fill=(120,80,55,255))
fin(im).save('b2/art/bg.png')
im=canvas(300,300); d=ImageDraw.Draw(im)
stick(d,150,150,1.2,color=(40,35,60),body=(70,110,200),arm='hold',mouth='smile',seed=5)
d.rectangle((90*S,150*S,120*S,190*S),fill=(70,110,200,255))
fin(im).save('b2/art/fig.png')
im=canvas(120,160); d=ImageDraw.Draw(im)
d.rectangle((20*S,80*S,90*S,150*S),fill=(240,240,245,255),outline=(60,50,70,255),width=4*S); circ(d,(105,112),16,outline=(60,50,70,255),width=4)
for i,xx in enumerate((35,55,75)): jl(d,[(xx,70),(xx-6,50),(xx+6,30),(xx,10)],(200,200,210,200),4,seed=i)
fin(im).save('b2/art/cup.png')
im=canvas(160,160); d=ImageDraw.Draw(im); circ(d,(80,80),60,fill=(250,235,160,255),outline=(190,150,60,255),width=4); circ(d,(105,70),52,fill=(30,48,92,0)); fin(im).save('b2/art/moon.png')
