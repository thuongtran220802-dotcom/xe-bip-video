import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080),(40,170,255))
d=D2(ImageDraw.Draw(im))
d.rounded_rectangle([500,60,920,430],40,fill=(220,240,255),outline=NAVY,width=8)
cx,cy=710,245
for i in range(16):
    a=2*math.pi*i/16; r=90+70*(i%3)
    d.line([(cx,cy),(cx+r*math.cos(a),cy+r*math.sin(a)*0.8)],fill=NAVY,width=7)
for rr in (45,95):
    d.polygon([(cx+rr*math.cos(2*math.pi*i/16),cy+rr*math.sin(2*math.pi*i/16)*0.8) for i in range(16)],outline=NAVY)
ell(d,cx,cy,14,14,RD,NAVY,4)
txt(d,260,110,"KÍNH XE",110,WHITE,10,NAVY,maxw=440)
d.rounded_rectangle([30,180,490,290],34,fill=YE,outline=WHITE,width=5)
txt(d,260,240,"KHÔNG VỠ?",84,NAVY,0,WHITE,maxw=420)
txt(d,260,390,"BÍ MẬT 3 LỚP",62,WHITE,6,NAVY,maxw=460)
im.save(sys.argv[1],optimize=True)
