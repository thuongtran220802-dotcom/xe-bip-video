import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from scenes import bike_side,drops
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080)); d=D2(ImageDraw.Draw(im))
d.rectangle([0,0,960,540],fill=(40,70,120))
for i in range(60):
    x=(i*83)%960; y=(i*47)%540; d.line([(x,y),(x-14,y+36)],fill=(190,215,255),width=3)
d.rectangle([0,440,960,540],fill=(60,64,80))
for k in range(5): d.rectangle([k*200+20,485,k*200+120,495],fill=(225,228,235))
bike_side(d,330,462,0,2.0,col=(236,66,66),helm=YE)
ell(d,330,460,85,12,(110,170,230))
txt(d,480,72,"MƯA ĐẦU",110,YE,12,NAVY,maxw=900)
d.rounded_rectangle([570,150,930,225],30,fill=(236,66,66),outline=WHITE,width=5)
txt(d,750,188,"TRƠN NHẤT!",58,WHITE)
im.save(sys.argv[1],optimize=True)
