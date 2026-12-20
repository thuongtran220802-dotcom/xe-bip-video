import math
from kit import *
from extra import *

def sstep(a,b,x):
    q=min(1,max(0,(x-a)/(b-a))); return q*q*(3-2*q)

def v_warn(d,c,s):
    q=pop(c.p)
    if q>0:
        d.polygon([(480,110),(480-130*q,110+220*q),(480+130*q,110+220*q)],fill=YE,outline=DARK,width=6)
        d.rounded_rectangle([468,110+70*q,492,110+150*q],10,fill=NAVY); ell(d,480,110+185*q,15*q,15*q,NAVY)
    tag(d,480,385,s,pop(c.p,0.3),RD,WHITE,38)

def v_year(d,c,y,sub):
    txt(d,480,190,y,190*pop(c.p),YE,10,NAVY); tag(d,480,330,sub,pop(c.p,0.4),WHITE,NAVY,40)
    d.rectangle([120,400,840,414],fill=(70,86,120)); d.rectangle([120,400,120+720*max(0.02,min(1,(int(y)-1880)/80)),414],fill=YE)
    txt(d,120,380,"1880",26,WHITE); txt(d,840,380,"1960",26,WHITE)

def v_crank(d,c,mode):
    d.rectangle([0,420,960,540],fill=(60,64,80)); d.rectangle([0,414,960,422],fill=(225,228,235))
    car_side(d,450,432,2.0,c.t,col=(214,70,60),spin=0,old=True)
    kick=False; flash=0
    if mode=="spin": a=c.t*5
    else:
        a=c.p*4
        if c.p>1.4:
            q=min(1,(c.p-1.4)/0.35); a=5.6-q*14; kick=True; flash=pop(c.p,1.4,0.3)
    hx,hy=676+12*math.cos(a),362+36*math.sin(a)
    d.line([(655,362),(690,362)],fill=(70,72,84),width=8); d.line([(690,362),(hx,hy)],fill=(70,72,84),width=7); ell(d,hx,hy,9,9,YE,DARK,2)
    person(d,820,438,1.1,ORG,c.t,shock=kick)
    d.line([(808,342),(hx+4,hy)],fill=SKIN,width=8)
    if kick and flash>0:
        txt(d,640,285,"BỊCH!",70*flash,RD,6,WHITE)
        for k in range(8):
            ang=k*math.pi/4; d.line([(hx+20*math.cos(ang),hy+20*math.sin(ang)),(hx+(20+26*flash)*math.cos(ang),hy+(20+26*flash)*math.sin(ang))],fill=YE,width=5)
    tag(d,480,120,"QUAY TAY ĐỂ NỔ MÁY" if mode=="spin" else "MÁY NỔ NGƯỢC: TAY QUAY GIẬT LẠI",1,YE,NAVY,32)

def v_starter(d,c,n):
    data=[("ẮC QUY","cấp điện",BL),("MÔ TƠ ĐỀ","quay thay tay",ORG),("BÁNH RĂNG","tăng lực quay",(160,90,220)),("ĐỘNG CƠ","bắt lửa, tự chạy",GR)]
    for i in range(min(n,4)):
        p=pop(c.p) if i==n-1 else 1
        cx=125+i*240
        card(d,cx,250,215,200,WHITE,p)
        if p<0.9: continue
        ell(d,cx,190,24,24,data[i][2],DARK,2); txt(d,cx,189,str(i+1),30,WHITE,2)
        txt(d,cx,250,data[i][0],34,NAVY,maxw=190); txt(d,cx,300,data[i][1],26,NAVY,maxw=190)
        if i<n-1 or (i==n-1 and n==4): pass
        if i>0: d.polygon([(cx-106,250),(cx-130,236),(cx-130,264)],fill=YE,outline=DARK,width=2)
    if n>=4: tag(d,480,400,"BẤM LÀ NỔ, KHÔNG CẦN SỨC",pop(c.p,0.5),YE,NAVY,34)

