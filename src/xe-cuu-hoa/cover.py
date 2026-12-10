import math
from art import *
im=Image.new("RGB",(W,H),(255,225,70)); d=ImageDraw.Draw(im)
for k in range(24):
    a0=k*math.pi/12; a1=a0+math.pi/24
    d.polygon([(480,330),(480+900*math.cos(a0),330+900*math.sin(a0)),(480+900*math.cos(a1),330+900*math.sin(a1))],fill=(255,240,130))
d.rectangle([0,430,W,H],fill=(85,90,105)); d.rectangle([0,424,W,434],fill=(235,235,235))
for x in range(0,W,120): d.rounded_rectangle([x,490,x+70,500],4,fill=(250,240,150))
truck(d,640,472,1.85,0.5,dirn=1,ladder=0.6)
bip(d,170,490,1.7,0.5,mouth="o")
text_c(d,(480,70),"XE CỨU HỎA",96,RED,WHITE,10)
text_c(d,(480,150),"GỌI SỐ 114!",70,(30,100,220),WHITE,8)
rr(d,[90,215,410,273],26,(60,170,80),DARK,4); text_c(d,(250,244),"BÉ HỌC MÀU ĐỎ",32,WHITE,DARK,4)
im.resize((1280,720),Image.LANCZOS).save("cover.png")
