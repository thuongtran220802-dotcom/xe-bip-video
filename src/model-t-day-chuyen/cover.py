import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from extra import car_side
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080)); d=D2(ImageDraw.Draw(im))
d.rectangle([0,0,960,540],fill=(255,204,30))
d.rectangle([0,400,960,540],fill=(50,56,76)); d.rectangle([0,396,960,406],fill=(90,98,120))
car_side(d,500,415,2.6,0,col=(236,66,66),old=True,spin=0)
txt(d,480,70,"24 GIÂY = 1 CHIẾC XE",86,NAVY,0,WHITE,maxw=900)
d.rounded_rectangle([200,440,760,510],28,fill=(214,40,40),outline=WHITE,width=5)
txt(d,480,476,"BÍ MẬT CỦA FORD MODEL T",40,WHITE,maxw=520)
im.save(sys.argv[1],optimize=True)
