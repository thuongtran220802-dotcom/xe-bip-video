import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080),(255,204,30))
d=D2(ImageDraw.Draw(im))
d.rounded_rectangle([560,40,860,500],50,fill=NAVY,outline=WHITE,width=8)
for i,c in enumerate((RD,YE,GR)):
    ell(d,710,130+i*140,56,56,c,WHITE,5)
d.rectangle([700,500,720,540],fill=NAVY)
# tia lửa
for a in range(0,360,40):
    x=710+190*math.cos(math.radians(a)); y=130+95*math.sin(math.radians(a))
    d.polygon([(710,130),(x-14,y),(x+14,y)],fill=ORG)
ell(d,710,130,60,60,RD,WHITE,6)
txt(d,290,110,"ĐÈN XANH ĐỎ",96,NAVY,0,WHITE,maxw=520)
d.rounded_rectangle([40,190,520,290],34,fill=(214,40,40),outline=WHITE,width=5)
txt(d,280,250,"TỪNG NỔ?!",78,WHITE,0,NAVY,maxw=440)
txt(d,290,380,"LONDON 1868",64,NAVY,0,WHITE,maxw=500)
im.save(sys.argv[1],optimize=True)
