import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from extra import car_side
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080),(255,204,30))
d=D2(ImageDraw.Draw(im))
d.rectangle([0,425,960,540],fill=(40,48,76))
# gương lớn
d.polygon([(690,240),(150,350),(150,420)],fill=(150,200,250))
car_side(d,690,470,2.0,0,col=RD,old=True,spin=0)
d.rounded_rectangle([660,218,720,246],10,fill=(195,234,255),outline=DARK,width=5)
car_side(d,250,470,1.3,0,col=BL,spin=0)
txt(d,480,58,"GƯƠNG CHIẾU HẬU",92,NAVY,0,WHITE,maxw=900)
d.rounded_rectangle([230,108,730,178],30,fill=(214,40,40),outline=WHITE,width=5)
txt(d,480,143,"GÂY TRANH CÃI?",54,WHITE,0,NAVY,maxw=500)
im.save(sys.argv[1],optimize=True)
