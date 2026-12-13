import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scenes import *
im,d=bg("blue")
d.rectangle([0,430,960,540],fill=(86,90,106)); d.rectangle([0,424,960,434],fill=WHITE)
for x in range(20,960,130): d.rectangle([x,510,x+70,522],fill=(250,235,130))
bac_den(d,795,1.0,"r",False,s=1.18,base=500)
bip(d,345,475,2.35,0.5,0,1,mouth="smile")
text_c(d,(355,85),"ĐÈN ĐỎ",100,RD,WHITE,11)
text_c(d,(355,185),"DỪNG LẠI!",90,YE,DARK,10)
rr(d,[125,468,575,526],26,GR,WHITE,5); text_c(d,(350,497),"BÉ HỌC GIAO THÔNG",33,WHITE,DARK,4)
im.resize((1280,720),Image.LANCZOS).save(sys.argv[1]+"/cover.png",optimize=True)
