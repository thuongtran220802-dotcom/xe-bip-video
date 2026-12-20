import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from extra import car_side
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080)); d=D2(ImageDraw.Draw(im))
d.rectangle([0,0,960,540],fill=(255,204,30))
d.rectangle([0,400,960,540],fill=(50,56,76)); d.rectangle([0,396,960,406],fill=(90,98,120))
car_side(d,400,424,1.9,0,col=(214,60,60),old=True,spin=0)
hx,hy=700,352
d.line([(585,350),(625,350)],fill=(60,62,74),width=9); d.line([(625,350),(636,385)],fill=(60,62,74),width=8); ell(d,636,389,11,11,(255,204,30),DARK,3)
person(d,790,432,1.15,ORG,0,shock=True)
txt(d,480,58,"QUAY TAY",84,NAVY,0,WHITE,maxw=900)
txt(d,480,140,"MỚI NỔ MÁY?",84,(214,40,40),0,WHITE,maxw=900)
d.rounded_rectangle([60,445,440,515],28,fill=(214,40,40),outline=WHITE,width=5)
txt(d,250,480,"VÌ SAO NGÀY XƯA?",40,WHITE,maxw=340)
im.save(sys.argv[1],optimize=True)
