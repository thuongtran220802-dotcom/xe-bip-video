import sys
from scenes import *
from common import _new
# nền vàng cam sáng
im,d=_new()
d.rectangle([0,0,960,540],fill=(255,196,30))
for k in range(20):
    a0=k*math.pi/10; a1=a0+math.pi/20
    d.polygon([(660,300),(660+900*math.cos(a0),300+900*math.sin(a0)),(660+900*math.cos(a1),300+900*math.sin(a1))],fill=(255,218,60))
robot(d,720,530,2.0,0.2,hl=(548,250),hr=(895,205),talk=False)
cat(d,548,240,1.55,0.2,False)
text_c(d,(255,95),"RÔ BỐT",105,RD,WHITE,10)
text_c(d,(255,215),"CỨU HỘ",105,(30,90,200),WHITE,10)
rr(d,[55,300,455,420],34,RD,WHITE,8); text_c(d,(255,360),"GỌI 115",80,WHITE,DARK,6)
ambulance(d,255,515,0.82,0.2)
im.save("out/cover.png",optimize=True)
