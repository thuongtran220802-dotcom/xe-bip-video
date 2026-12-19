import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from extra import v_belt
from PIL import Image, ImageDraw
im,d=bg("sky",0)
class C: p=3.0; t=0; gt=0; n=1
d.rectangle([0,0,960,540],fill=(255,204,30))
d.rectangle([0,0,960,540],fill=(255,204,30))
v_belt(d,C,3)
d.rectangle([0,0,960,138],fill=(255,204,30))
txt(d,480,64,"DÂY AN TOÀN 3 ĐIỂM",84,NAVY,0,WHITE,maxw=900)
d.rounded_rectangle([170,462,790,525],26,fill=(214,40,40),outline=WHITE,width=5)
txt(d,480,494,"TẶNG MIỄN PHÍ CHO CẢ THẾ GIỚI",36,WHITE,maxw=580)
im.save(sys.argv[1],optimize=True)
