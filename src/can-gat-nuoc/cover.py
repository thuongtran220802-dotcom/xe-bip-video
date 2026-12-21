import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from scenes import snow
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080)); d=D2(ImageDraw.Draw(im))
d.rectangle([0,0,960,540],fill=(255,204,30))
d.rounded_rectangle([40,200,920,520],40,fill=(40,52,80),outline=DARK,width=5)
d.rounded_rectangle([70,225,890,495],26,fill=(180,215,240))
snow(d,1.7,90,230,490,80,880,WHITE,40)
a=math.radians(48); px,py=480,490
tx,ty=px+330*math.cos(a),py-330*math.sin(a); bx,by=px+130*math.cos(a),py-130*math.sin(a)
d.line([(px,py),(tx,ty)],fill=(60,64,80),width=9); d.line([(bx,by),(tx,ty)],fill=BLACK,width=16); ell(d,px,py,15,15,RD,DARK,3)
txt(d,480,54,"GẠT NƯỚC",120,NAVY,0,WHITE,maxw=900)
txt(d,480,160,"BỊ CHÊ VÔ DỤNG?",84,(214,40,40),0,WHITE,maxw=900)
d.rounded_rectangle([560,430,920,505],30,fill=(214,40,40),outline=WHITE,width=5)
txt(d,740,468,"CHUYỆN CÓ THẬT",40,WHITE,maxw=320)
im.save(sys.argv[1],optimize=True)
