import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from scenes import _cabin
from PIL import Image, ImageDraw
# lớp khoang xe
lay=Image.new("RGB",(1920,1080),(255,204,30)); dl=D2(ImageDraw.Draw(lay))
_cabin(dl,40,None,1.0); txt(dl,260,340,"BÙM!",90,RD,6,WHITE)
lay=lay.crop((200,190,1720,900)).resize((1216,568))
im=Image.new("RGB",(1920,1080),(255,204,30)); im.paste(lay,(352,410))
d=D2(ImageDraw.Draw(im))
txt(d,480,50,"TÚI KHÍ NỔ",104,NAVY,0,WHITE,maxw=900)
txt(d,480,132,"TRONG BAO LÂU?",76,(214,40,40),0,WHITE,maxw=900)
d.rounded_rectangle([590,468,930,525],26,fill=(214,40,40),outline=WHITE,width=5)
txt(d,760,497,"NHANH HƠN CHỚP MẮT",28,WHITE,maxw=300)
im.save(sys.argv[1],optimize=True)
