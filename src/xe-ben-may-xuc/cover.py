import math
from art import *
im=Image.new("RGB",(W,H),(90,200,255)); d=ImageDraw.Draw(im)
for k in range(24):
    a0=k*math.pi/12; a1=a0+math.pi/24
    d.polygon([(480,330),(480+900*math.cos(a0),330+900*math.sin(a0)),(480+900*math.cos(a1),330+900*math.sin(a1))],fill=(130,220,255))
d.rectangle([0,440,W,H],fill=(215,185,120)); d.rectangle([0,434,W,444],fill=(120,200,110))
sand(d,470,470,1.6)
digger(d,770,500,1.9,0.5,phase=0.3,dirn=-1,bucket_full=True)
dump(d,300,505,1.7,0.5,dirn=1,tilt=0.0,load=1.0)
bip(d,120,520,1.0,0.5,mouth="o") if False else None
text_c(d,(480,70),"XE BEN & MÁY XÚC",84,YEL,DARK,10)
rr(d,[250,130,710,195],28,(60,170,80),DARK,4); text_c(d,(480,162),"BÉ HỌC MÀU VÀNG",44,WHITE,DARK,5)
text_c(d,(480,235),"ĐẾM 1 → 5",46,(255,90,60),WHITE,7)
im.resize((1280,720),Image.LANCZOS).save("cover.png")
