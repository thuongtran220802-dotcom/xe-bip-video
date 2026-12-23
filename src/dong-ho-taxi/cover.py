import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080),(255,204,30))
d=D2(ImageDraw.Draw(im))
# thân taxi
d.rounded_rectangle([60,330,420,500],40,fill=(236,66,66),outline=NAVY,width=6)
d.rounded_rectangle([130,260,350,350],34,fill=(236,66,66),outline=NAVY,width=6)
d.rounded_rectangle([150,275,245,340],14,fill=(190,226,255),outline=NAVY,width=4)
d.rounded_rectangle([255,275,335,340],14,fill=(190,226,255),outline=NAVY,width=4)
d.rounded_rectangle([200,235,280,265],10,fill=WHITE,outline=NAVY,width=4)
ell(d,150,500,44,44,BLACK,NAVY,4); ell(d,150,500,18,18,GRAY,NAVY,3)
ell(d,340,500,44,44,BLACK,NAVY,4); ell(d,340,500,18,18,GRAY,NAVY,3)
# đồng hồ tính tiền
d.rounded_rectangle([520,290,900,500],36,fill=NAVY,outline=WHITE,width=8)
d.rounded_rectangle([550,320,870,420],20,fill=(14,60,40),outline=GR,width=4)
txt(d,710,372,"12.500",96,(120,255,150),0,(14,60,40),maxw=300)
d.rounded_rectangle([570,436,690,480],16,fill=GR,outline=WHITE,width=3)
d.rounded_rectangle([730,436,850,480],16,fill=RD,outline=WHITE,width=3)
txt(d,480,74,"VÌ SAO GỌI",110,NAVY,0,WHITE,maxw=900)
d.rounded_rectangle([160,140,800,230],34,fill=(214,40,40),outline=WHITE,width=5)
txt(d,480,192,"LÀ TAXI?",62,WHITE,0,NAVY,maxw=560)
im.save(sys.argv[1],optimize=True)
