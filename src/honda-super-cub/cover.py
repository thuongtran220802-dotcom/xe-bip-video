import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from scenes import cub_side
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080)); d=D2(ImageDraw.Draw(im))
d.rectangle([0,0,960,540],fill=(255,204,30))
d.rectangle([0,440,960,540],fill=(70,74,90))
for k in range(5): d.rectangle([k*200+20,488,k*200+120,498],fill=(250,235,130))
cub_side(d,330,462,2.3,0,col=(228,40,40),rider=False,spin=0)
txt(d,480,70,"100 TRIỆU CHIẾC",100,NAVY,0,WHITE,maxw=900)
d.rounded_rectangle([540,150,930,235],30,fill=(214,40,40),outline=WHITE,width=5)
txt(d,735,192,"XE GÌ VẬY?",64,WHITE)
im.save(sys.argv[1],optimize=True)
