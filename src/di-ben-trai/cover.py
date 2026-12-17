import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from scenes import car_top
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080)); d=D2(ImageDraw.Draw(im))
d.rectangle([0,0,960,540],fill=(255,204,30))
d.rectangle([270,190,690,540],fill=(70,74,90))
for k in range(5): d.rectangle([473,200+k*75,487,240+k*75],fill=WHITE)
car_top(d,375,380,True,(230,50,50),1.9); car_top(d,585,380,True,BL,1.9)
for x,s,col in ((135,"TRÁI",(230,50,50)),(825,"PHẢI",BL)):
    d.rounded_rectangle([x-115,290,x+115,420],35,fill=col,outline=WHITE,width=7)
    txt(d,x,352,s,82,WHITE,4)
txt(d,480,100,"TRÁI HAY PHẢI?",125,NAVY,11,WHITE,maxw=900)
txt(d,480,365,"?",120,YE,9,NAVY)
im.save(sys.argv[1],optimize=True)
