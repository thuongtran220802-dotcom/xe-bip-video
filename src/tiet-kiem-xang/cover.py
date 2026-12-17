import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from scenes import bike_side,gauge
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080)); d=D2(ImageDraw.Draw(im))
d.rectangle([0,0,960,540],fill=(255,204,30))
d.rectangle([0,450,960,540],fill=(70,74,90))
bike_side(d,280,468,0,2.5,col=(228,40,40),helm=BL)
gauge(d,710,345,103,12)
txt(d,710,393,"XĂNG",34,NAVY)
txt(d,480,80,"XE UỐNG XĂNG?",112,NAVY,11,WHITE,maxw=900)
d.rounded_rectangle([500,145,900,218],30,fill=(214,40,40),outline=WHITE,width=5)
txt(d,700,180,"6 THÓI QUEN",52,WHITE)
im.save(sys.argv[1],optimize=True)
