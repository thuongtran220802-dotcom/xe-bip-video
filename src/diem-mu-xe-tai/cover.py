import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from scenes import truck_side,bike_side
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080)); d=D2(ImageDraw.Draw(im))
d.rectangle([0,0,960,540],fill=(255,204,30))
d.rectangle([0,455,960,540],fill=(70,74,90))
for k in range(9): d.rectangle([k*120,495,k*120+60,506],fill=WHITE)
d.polygon([(640,300),(590,465),(930,465)],fill=(228,40,40))
truck_side(d,330,465,0.2,1.3)
bike_side(d,790,465,0.2,1.55,col=BL,helm=RD)
txt(d,480,72,"XE TẢI KHÔNG THẤY BẠN!",90,NAVY,10,WHITE,maxw=900)
d.rounded_rectangle([680,135,930,225],30,fill=(214,40,40),outline=WHITE,width=5)
txt(d,805,179,"ĐIỂM MÙ",52,WHITE)
txt(d,850,285,"?",120,NAVY,9,WHITE)
im.save(sys.argv[1],optimize=True)
