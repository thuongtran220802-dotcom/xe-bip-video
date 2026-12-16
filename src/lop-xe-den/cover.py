import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from scenes import tyre
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080)); d=D2(ImageDraw.Draw(im))
d.rectangle([0,0,960,540],fill=(255,204,30))
for k in range(20):
    a=k*math.pi/10
    d.polygon([(640,330),(640+1200*math.cos(a),330+1200*math.sin(a)),(640+1200*math.cos(a+0.16),330+1200*math.sin(a+0.16))],fill=(255,220,70))
tyre(d,705,300,205,0.3)
txt(d,285,135,"SAO LỐP",128,NAVY,10,WHITE,maxw=500)
txt(d,285,285,"MÀU ĐEN?",128,(214,40,40),10,WHITE,maxw=500)
d.rounded_rectangle([40,385,530,465],30,fill=NAVY)
txt(d,285,423,"Ngày xưa nó TRẮNG!",44,WHITE,maxw=460)
tyre(d,585,440,72,0.8,white=True)
im.save(sys.argv[1],optimize=True)
