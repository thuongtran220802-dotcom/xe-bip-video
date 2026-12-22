import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080),(255,204,30))
d=D2(ImageDraw.Draw(im))
d.rectangle([0,455,960,540],fill=(40,48,76))
# lốp lớn
cx,cy,R=300,325,135
ell(d,cx,cy,R,R,BLACK,DARK,4); ell(d,cx,cy,R*0.58,R*0.58,(190,198,212),DARK,4); ell(d,cx,cy,R*0.2,R*0.2,GRAY,DARK,3)
for a in range(0,360,72):
    x=cx+R*0.38*math.cos(math.radians(a)); y=cy+R*0.38*math.sin(math.radians(a)); ell(d,x,y,9,9,GRAY,DARK,2)
# đồng hồ đo
gx,gy,gr=700,330,135
ell(d,gx,gy,gr,gr,WHITE,NAVY,6); ell(d,gx,gy,gr-18,gr-18,(236,244,255),None,0)
for i in range(11):
    a=math.radians(150+i*24); r1=gr-24; r2=gr-46
    d.line([(gx+r1*math.cos(a),gy+r1*math.sin(a)),(gx+r2*math.cos(a),gy+r2*math.sin(a))],fill=NAVY,width=4)
d.arc([gx-gr+18,gy-gr+18,gx+gr-18,gy+gr-18],150+3*24,150+7*24,fill=GR,width=14)
a=math.radians(150+5*24); d.line([(gx,gy),(gx+(gr-50)*math.cos(a),gy+(gr-50)*math.sin(a))],fill=RD,width=8); ell(d,gx,gy,12,12,NAVY)
txt(d,480,58,"LỐP XE BƠM",96,NAVY,0,WHITE,maxw=900)
d.rounded_rectangle([170,108,790,176],30,fill=(214,40,40),outline=WHITE,width=5)
txt(d,480,142,"BAO NHIÊU LÀ ĐỦ?",54,WHITE,0,NAVY,maxw=560)
im.save(sys.argv[1],optimize=True)
