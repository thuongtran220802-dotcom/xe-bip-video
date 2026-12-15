import sys,math,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scenes import *
from common import _new
im,d=_new()
d.rectangle([0,0,960,540],fill=(255,190,20))
for k in range(20):
    a0=k*math.pi/10; a1=a0+math.pi/20
    d.polygon([(640,320),(640+1100*math.cos(a0),320+1100*math.sin(a0)),(640+1100*math.cos(a1),320+1100*math.sin(a1))],fill=(255,220,60))
d.rectangle([0,455,960,540],fill=(86,90,108))
for k in range(16): d.rectangle([k*64,455,k*64+32,468],fill=(235,60,60)); d.rectangle([k*64+32,455,k*64+64,468],fill=WHITE)
text_c(d,(268,95),"XE ĐUA",118,(228,30,30),WHITE,11)
text_c(d,(268,228),"HỌC CHỮ",96,NAVY,WHITE,10)
for k,ch in enumerate("ABC"): tile(d,ch,605+k*138,82+(k%2)*36,122)
bipr(d,575,515,2.3,0.2,talk=False,speed=1)
im.save(sys.argv[1],optimize=True)
